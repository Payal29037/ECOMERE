# ECOMERE real-data pipeline — Milestone M1

## First integration: NASA POWER

The backend now exposes:

`GET /api/climate/point`

Example:

```text
http://localhost:8000/api/climate/point?latitude=22.7196&longitude=75.8577&start=20260101&end=20260107
```

Optional parameters:
- `T2M`: air temperature at 2 metres
- `RH2M`: relative humidity at 2 metres
- `WS10M`: wind speed at 10 metres
- `PRECTOTCORR`: corrected precipitation
- `ALLSKY_SFC_SW_DWN`: all-sky surface shortwave downward irradiance

Use comma-separated values in the `parameters` query parameter.

Official documentation:
- https://power.larc.nasa.gov/docs/services/api/temporal/daily/
- https://power.larc.nasa.gov/docs/services/

NASA POWER daily data supports point time series and JSON responses. Its grid resolution varies by parameter; it should not be described as street-level sensing.

## Data engineering rules

1. Preserve the original source URL, request coordinates, request dates and units.
2. Preserve missing values as null; do not silently convert missing values to zero.
3. Store the retrieval timestamp and dataset/product metadata.
4. Keep raw source responses separate from cleaned/derived indicators.
5. Do not use a single NASA grid point to claim ward-level variation.
6. Validate units and parameter meanings before calculating heat-risk or emissions indicators.

## Next adapters

- WorldPop: population and age/sex estimates using the official API.
- Copernicus CDS / ERA5: gridded reanalysis datasets; CDS API credentials and dataset-specific request setup are required.
- Local administrative boundaries: verified ward polygons for spatial aggregation.

## Validation checklist

- [ ] API returns records for a known date range
- [ ] Units are visible in the response
- [ ] Missing values remain null
- [ ] Invalid dates and coordinates return HTTP 400
- [ ] Upstream outages return HTTP 502
- [ ] Every derived metric stores its source and calculation method
