# Warehouse_MDM (`whmdm`)

A DataWarehouse-native Master Data Management solution — **"dbt-style MDM."**

Configure in YAML, run a CLI, and get golden records, full lineage, history, and
unmerge — all computed **inside your existing data warehouse**. No data ever leaves
the warehouse.

## Why this exists

Enterprise MDM (Reltio, Informatica, Profisee) is expensive and requires moving your
data into their platform. Open-source matchers (Splink, Zingg, Dedupe) solve *matching
only* — they leave standardization, survivorship, golden-record construction, history,
and unmerge to you. `whmdm` covers the full pipeline end to end, embedding Splink as
the matching engine.

### What `whmdm` adds on top of a matcher
1. **Standardization** — reusable cleaning rules (names, emails, phones, addresses).
2. **Survivorship engine** — declarative YAML rules build the golden record.
3. **Non-destructive golden records** — source rows are never altered; a *mapping table*
   links source records to golden IDs.
4. **Unmerge / exceptions** — reverse a bad merge and keep it reversed.
5. **History & audit** — SCD2 snapshots of golden records and the mapping.
6. **One config, whole pipeline** — `standardize → block → match → survive → publish`.

## Quickstart (DuckDB, no warehouse account needed)

```bash
pip install -e ".[dev]"
whmdm init                       # scaffold a config + demo data
whmdm run --config configs/example_customer.yml
whmdm unmerge --config configs/example_customer.yml --record-a <id> --record-b <id>
```

## Pipeline

```
sources ──▶ standardize ──▶ block ──▶ match ──▶ survive ──▶ publish
                                       (Splink / SQL)        │
                                                             ▼
                       golden_<entity>  map_<entity>  exceptions_<entity>  hist_<entity>
```

## Output tables

| Table                 | Purpose                                              |
|-----------------------|------------------------------------------------------|
| `golden_<entity>`     | Derived golden records (rebuilt every run)           |
| `map_<entity>`        | source → golden mapping; merge metadata; `is_active` |
| `exceptions_<entity>` | never_match / always_match overrides                 |
| `hist_<entity>`       | SCD2 history of the golden record                    |

Golden records are **always derivable** from `sources + map + exceptions`.

## Non-goals for v1
- No AI/LLM config layer · No steward review UI · No real-time sync back to sources
- Single entity type (customer/person) · No multi-warehouse federation

See [docs/architecture.md](docs/architecture.md) and
[docs/comparison-splink-zingg.md](docs/comparison-splink-zingg.md).

## Backends
- **v1:** DuckDB (free, local, zero-setup) + Snowflake.

## License
Apache-2.0
