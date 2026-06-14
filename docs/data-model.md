# Core data model

The data model is the heart of the project. Golden records are **always derivable**
from `sources + map + exceptions`.

## `map_<entity>`
Links source records to golden IDs. Source rows are never altered.

| column             | notes                                              |
|--------------------|----------------------------------------------------|
| source_system      | which source                                       |
| source_record_id   | id within that source                              |
| golden_id          | assigned golden record id                          |
| match_rule_id      | rule that produced the link                        |
| match_score        | probability/score for the link                     |
| merged_at          | when the link was created                          |
| is_active          | false after an unmerge                             |
| deactivated_at     | when deactivated (nullable)                        |
| deactivated_reason | audit reason (nullable)                            |

## `exceptions_<entity>`
Manual overrides that the matcher must honor.

| column         | notes                                  |
|----------------|----------------------------------------|
| record_a       | source record (system:id)              |
| record_b       | source record (system:id)              |
| exception_type | `never_match` \| `always_match`        |
| created_at     | timestamp                              |
| created_by     | actor                                  |
| note           | free text                              |

## `hist_<entity>`
SCD Type 2 history over the golden record.

| column     | notes                          |
|------------|--------------------------------|
| valid_from | version start                  |
| valid_to   | version end (nullable)         |
| is_current | true for the live version      |
| ...        | golden record fields           |

## `golden_<entity>`
Derived golden records, rebuilt every run. Every field is traceable to the source
record + survivorship rule that produced it.

## Idempotency requirement
Deleting `golden_<entity>` and rebuilding from `sources + map + exceptions` must
produce identical results.
