"""NASA POWER point-data adapter.

This adapter fetches daily meteorological data for a coordinate.
NASA POWER is gridded/reanalysis-derived data, not a street-level sensor.
"""
from datetime import datetime
from typing import Any
import requests

BASE_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"
ALLOWED_PARAMETERS = {
    "T2M", "RH2M", "WS10M", "PRECTOTCORR", "ALLSKY_SFC_SW_DWN"
}

class NASADataError(RuntimeError):
    pass

def _validate_date(value: str, field: str) -> str:
    try:
        datetime.strptime(value, "%Y%m%d")
    except ValueError as exc:
        raise ValueError(f"{field} must use YYYYMMDD format") from exc
    return value

def fetch_daily_point(
    latitude: float,
    longitude: float,
    start: str,
    end: str,
    parameters: list[str] | None = None,
) -> dict[str, Any]:
    if not -90 <= latitude <= 90:
        raise ValueError("latitude must be between -90 and 90")
    if not -180 <= longitude <= 180:
        raise ValueError("longitude must be between -180 and 180")

    start = _validate_date(start, "start")
    end = _validate_date(end, "end")
    if start > end:
        raise ValueError("start must be on or before end")

    selected = parameters or ["T2M", "RH2M", "WS10M", "PRECTOTCORR"]
    invalid = set(selected) - ALLOWED_PARAMETERS
    if invalid:
        raise ValueError(f"Unsupported parameters: {', '.join(sorted(invalid))}")

    params = {
        "start": start,
        "end": end,
        "latitude": latitude,
        "longitude": longitude,
        "community": "SB",
        "parameters": ",".join(selected),
        "format": "JSON",
        "time-standard": "UTC",
    }
    try:
        response = requests.get(BASE_URL, params=params, timeout=45)
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise NASADataError(f"NASA POWER request failed: {exc}") from exc
    except ValueError as exc:
        raise NASADataError("NASA POWER returned a non-JSON response") from exc

    if payload.get("messages"):
        messages = payload["messages"]
        if isinstance(messages, list) and messages:
            raise NASADataError("; ".join(str(x) for x in messages))

    properties = payload.get("properties", {})
    parameter_data = properties.get("parameter", {})
    if not parameter_data:
        raise NASADataError("NASA POWER response did not contain parameter data")

    dates = sorted({day for series in parameter_data.values() for day in series})
    records = []
    for day in dates:
        row = {"date": f"{day[:4]}-{day[4:6]}-{day[6:8]}"}
        for name, series in parameter_data.items():
            value = series.get(day)
            # NASA POWER uses -999 for missing values in some products.
            row[name] = None if value is None or value == -999 else value
        records.append(row)

    return {
        "source": "NASA POWER",
        "source_url": response.url,
        "latitude": latitude,
        "longitude": longitude,
        "requested_start": start,
        "requested_end": end,
        "community": "SB",
        "units": payload.get("parameters", {}),
        "records": records,
        "metadata": payload.get("header", {}),
        "limitations": [
            "NASA POWER provides gridded analysis-ready data; it is not a local weather-station observation.",
            "Spatial resolution varies by parameter. Do not interpret a point request as block-level measurement.",
            "Missing values are returned as null. Preserve source, units, dates and processing metadata."
        ]
    }
