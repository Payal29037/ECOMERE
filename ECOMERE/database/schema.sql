-- ECOMERE PostgreSQL + PostGIS starter schema.
-- This schema is supplied for the next persistence milestone.
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS locations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  admin_level TEXT,
  source_name TEXT,
  source_url TEXT,
  geom GEOMETRY(MULTIPOLYGON, 4326),
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS indicators (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  location_id UUID REFERENCES locations(id) ON DELETE CASCADE,
  indicator_key TEXT NOT NULL,
  value NUMERIC NOT NULL,
  unit TEXT,
  period_start DATE,
  period_end DATE,
  source_name TEXT NOT NULL,
  source_url TEXT,
  uncertainty_note TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS interventions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  slug TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  description TEXT,
  intervention_type TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS intervention_scenarios (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  location_id UUID REFERENCES locations(id),
  intervention_id UUID REFERENCES interventions(id),
  budget_amount NUMERIC,
  currency CHAR(3) DEFAULT 'INR',
  estimated_co2e_tonnes NUMERIC,
  estimated_beneficiaries INTEGER,
  impact_status TEXT CHECK (impact_status IN ('potential','implemented','verified')) DEFAULT 'potential',
  assumptions JSONB DEFAULT '{}'::jsonb,
  evidence_refs JSONB DEFAULT '[]'::jsonb,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS evidence_documents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title TEXT NOT NULL,
  publisher TEXT,
  source_url TEXT NOT NULL,
  publication_date DATE,
  document_type TEXT,
  review_status TEXT DEFAULT 'unreviewed',
  metadata JSONB DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ DEFAULT now()
);
