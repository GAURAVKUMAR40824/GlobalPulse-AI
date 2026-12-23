# Initial data dictionary

| Field | Type | Meaning | Rule |
|---|---|---|---|
| country_code | VARCHAR(3) | ISO-style country identifier | Required |
| country_name | TEXT | Country display name | Required |
| year | SMALLINT | Observation year | Required; plausible range 1900–2100 |
| indicator_code | TEXT | Stable source indicator ID | Required |
| indicator_name | TEXT | Human-readable indicator | Required |
| value | DOUBLE PRECISION | Numeric observation | Nullable when source reports missing |
| unit | TEXT | %, USD, index, tonnes, etc. | Recommended |
| source | TEXT | Dataset/provider name | Required |
| retrieved_at | TIMESTAMP | Ingestion timestamp | Required |

Natural key: `(country_code, year, indicator_code)`.
