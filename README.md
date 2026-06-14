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

## Quickstart

`whmdm` is warehouse-native and dbt-style: it reads the RAW source tables that
already live in your warehouse. The whole MDM data model lives in **one YAML config**
— inspired by Reltio's L3 tenant configuration (entity types, attributes, match
rules, survivorship), expressed in YAML instead of JSON. No data is copied out.

```bash
pip install -e ".[dev]"
whmdm init                       # scaffold a single project config: whmdm.yml
# edit whmdm.yml: define entities, point each source at its warehouse table
whmdm run --config whmdm.yml
whmdm unmerge --config whmdm.yml --record-a <id> --record-b <id>
```

The config defines a list of **entity types** — add or rename them freely
(`Person`, `Customer`, …). The shipped template models life-sciences master data —
**HCP** (Health Care Professional) and **HCO** (Health Care Organization) — with
**IQVIA OneKey** and **Veeva Network** source mappings as worked examples.

### Config shape (abridged)
```yaml
sources:
  - { name: onekey }
  - { name: veeva }

entities:
  - name: HCP
    attributes:
      - { name: NPI, type: String, identifier: true }
      - name: Address
        type: Nested
        attributes: [ { name: City }, { name: State }, { name: PostalCode } ]
    source_mappings:
      - source: onekey
        from: RAW.ONEKEY.HCP
        record_id: individual_eid
        map: { NPI: npi_number, Address.City: city }
    match:
      - { name: exact_npi, scope: automatic, comparators: [ { attribute: NPI, method: exact } ] }
    survivorship:
      - { attribute: NPI, rule: source_priority, priority: [onekey, veeva] }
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
- Healthcare entities first (HCP, HCO) · No multi-warehouse federation

See [docs/architecture.md](docs/architecture.md) and
[docs/comparison-splink-zingg.md](docs/comparison-splink-zingg.md).

## Backends
- **v1:** DuckDB (free, local, zero-setup) + Snowflake.

## License
Apache-2.0
