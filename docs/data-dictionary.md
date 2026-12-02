# Data Dictionary and Usage Notes

## Provenance classes

| Field | Meaning |
|---|---|
| `evidence_class` | Provenance class assigned to a record; generated scenarios use `synthetic`. |
| `verification_status` | Verification state; generated scenario records use `synthetic_not_verified`. |
| `source_record_id` | Identifier for a supporting source record, when available; synthetic scenarios may leave this blank. |

## Synthetic scenario interpretation

The 1,748,000-row scenario dataset is designed to support development and testing of the Punjab business feasibility workflow. Financial values are generated planning assumptions. They do not represent verified rents, revenue, demand, costs, profits, or actual operating businesses.

## Handling recommendations

- Preserve the provenance fields in all derived datasets.
- Do not mix synthetic assumptions with surveyed/verified observations without an explicit provenance label.
- Use locality and category reference data to validate coverage.
- Maintain train/validation/test separation at locality or scenario-group level where appropriate to reduce leakage.
- Document any transformations, filters, and assumptions in the pipeline.
