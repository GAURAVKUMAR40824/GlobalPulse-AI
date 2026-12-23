-- PostgreSQL-compatible starter schema
CREATE TABLE IF NOT EXISTS dim_country (
    country_code VARCHAR(3) PRIMARY KEY,
    country_name TEXT NOT NULL,
    region TEXT,
    income_group TEXT
);

CREATE TABLE IF NOT EXISTS dim_indicator (
    indicator_code TEXT PRIMARY KEY,
    indicator_name TEXT NOT NULL,
    topic TEXT NOT NULL,
    unit TEXT
);

CREATE TABLE IF NOT EXISTS fact_indicator (
    country_code VARCHAR(3) NOT NULL REFERENCES dim_country(country_code),
    indicator_code TEXT NOT NULL REFERENCES dim_indicator(indicator_code),
    year SMALLINT NOT NULL CHECK (year BETWEEN 1900 AND 2100),
    value DOUBLE PRECISION,
    source TEXT NOT NULL,
    retrieved_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (country_code, indicator_code, year)
);

CREATE INDEX IF NOT EXISTS idx_fact_indicator_year ON fact_indicator(year);
CREATE INDEX IF NOT EXISTS idx_fact_indicator_indicator_year ON fact_indicator(indicator_code, year);
