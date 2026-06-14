# Where Splink/Zingg end and Warehouse-MDM begins

Splink, Zingg, and Dedupe are excellent **matchers**. They answer one question:
"do these records refer to the same entity?" `whmdm` embeds a matcher (Splink) and
builds the rest of the MDM pipeline around it.

| Capability                          | Splink / Zingg | Warehouse-MDM |
|-------------------------------------|:--------------:|:-------------:|
| Probabilistic matching              | ✅             | ✅ (via Splink) |
| Standardization layer               | ⚠️ DIY         | ✅            |
| Survivorship / golden record build  | ❌             | ✅            |
| Non-destructive source→golden map   | ❌             | ✅            |
| Unmerge that stays reversed         | ❌             | ✅            |
| SCD2 history & audit                | ❌             | ✅            |
| One YAML drives the whole pipeline  | ❌             | ✅            |

## The "it's just a wrapper" objection
The matching is deliberately delegated — matching is a solved problem. The original
work is the **mapping / survivorship / unmerge / history** layers. Matching is one of
six phases, isolated behind a swappable `Matcher` interface.
