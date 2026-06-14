# Architecture

> Constraints are features. All heavy data processing happens **in the warehouse**.
> Python orchestrates and generates SQL; it never pulls full datasets into memory.

## Form factor
- Python library + CLI: `whmdm init`, `whmdm run`, `whmdm unmerge`.

## Pipeline
```
sources ─▶ standardize ─▶ block ─▶ match ─▶ survive ─▶ publish
                                    │
                          Splink (probabilistic)
                          native SQL (deterministic)
```

## Layers / modules
| Module                | Responsibility                                            |
|-----------------------|-----------------------------------------------------------|
| `config`              | Parse + validate the single YAML config                   |
| `backends`            | Execute SQL in DuckDB / Snowflake (only place SQL runs)   |
| `standardize`         | Cleaning rules → SQL expressions                          |
| `match`               | Blocking + deterministic + Splink behind `Matcher`        |
| `survive`             | Survivorship rules → golden record SQL                    |
| `history`             | SCD2 snapshots + unmerge                                   |
| `publish`             | Materialize golden_/map_/exceptions_/hist_                |

## The never-destroy mapping architecture
Source rows are never merged or altered. A `map_<entity>` table links each source
record to a `golden_id`. Golden records are **views/tables rebuilt from the mapping**,
so they are always derivable from `sources + map + exceptions`.

### Why unmerge is hard in classical MDM
Classical MDM physically merges records, destroying the originals — reversing a merge
means reconstructing data that no longer exists, and the next pipeline run happily
re-merges them. Here, unmerge is non-destructive: deactivate the mapping rows and write
a `never_match` exception. The next run honors the exception, so the unmerge **stays
reversed**, and SCD2 history preserves both the before and after states.

## Idempotency
Deleting the golden table and rerunning must produce identical results. Achieved by
deriving everything from `sources + map + exceptions` with deterministic SQL.

## Distribution play
Optionally emit ready-made dbt models so dbt users can adopt the output directly.
