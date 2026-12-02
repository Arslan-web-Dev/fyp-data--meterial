# Punjab Business Feasibility Dataset

Dataset materials for the **AI-Powered Business Feasibility Advisor — Punjab, Pakistan** project.

## Dataset overview

- Geographic scope: 287 urban localities in Punjab, Pakistan.
- Scenario rows: 1,748,000.
- Business categories: 35.
- Partitioning: 20 CSV parts, with 87,400 data rows per part (plus one header row).
- The generated scenario financial records are **synthetic planning scenarios**, not verified observations or survey measurements.

## Important data-quality notice

Fields such as rent, sales, costs, revenue, and profit in the generated scenario dataset are synthetic assumptions intended for prototyping, pipeline development, testing, and model experimentation. They must not be presented as verified market facts or used as a substitute for field research. The records are marked with `evidence_class=synthetic` and `verification_status=synthetic_not_verified`.

Use the separate research/market-range source files and authoritative sources to verify local market values before drawing real-world conclusions.

## Repository contents

- `docs/data-dictionary.md` — provenance and usage notes.
- `scripts/merge_dataset_parts.py` — validates all numbered CSV parts and optionally joins them into one CSV.
- `.gitignore` — prevents large generated data files and local secrets from being committed accidentally.

## Dataset files

The 20-way split archive contains:

- `Punjab_Dataset_Part_01_of_20.csv` through `Punjab_Dataset_Part_20_of_20.csv`
- `README_20_Parts.txt`

The parts are consecutive slices of the same combined dataset. Every part repeats the CSV header. When reconstructing the combined CSV, retain the first header only and append the data rows from parts 01 through 20 in order.

Other project data artifacts created alongside the scenario dataset include:

- `Punjab_Full_Dataset_Locality_Manifest_QA.xlsx` — locality allocation and QA manifest.
- `Punjab_Top10_Cities_Business_Feasibility_100K.csv` — smaller 100,000-row subset.
- `Punjab_Top10_Cities_Market_Range_Master_Research.csv` — research tracking/range source.
- `Punjab_Top10_Cities_Market_Range_Master_FILLED.csv` — populated market-range working file.

Large generated CSVs and ZIP archives are not committed to this repository through the current GitHub file-upload interface. Place them in Git LFS or a suitable dataset/object-storage service, then add the resulting download location and checksums here.

## Suggested repository layout

```text
.
├── README.md
├── .gitignore
├── data/
│   ├── raw/                 # Source/reference material
│   ├── processed/           # Cleaned and validated datasets
│   ├── synthetic/           # Synthetic scenario CSV parts
│   └── manifests/           # Locality manifests and QA reports
├── docs/
│   └── data-dictionary.md
└── scripts/
    └── merge_dataset_parts.py
```

## Validate or merge the 20 parts

Run validation only:

```bash
python scripts/merge_dataset_parts.py --input-dir ./data/synthetic --validate-only
```

Merge the parts in numerical order, keeping only one header:

```bash
python scripts/merge_dataset_parts.py --input-dir ./data/synthetic --output ./data/processed/punjab_all.csv
```

By default, the script checks for 20 parts and exactly 1,748,000 data rows. Use `--parts` and `--expected-data-rows` when working with a different export.

## Reproducibility and validation

Before model training or evaluation:

1. Validate column names and data types across all parts.
2. Confirm scenario IDs are unique after concatenation.
3. Check locality and category coverage against the approved master register.
4. Keep synthetic and observed evidence classes separate in every split.
5. Do not report model performance on synthetic-only data as real-world predictive accuracy.

## Project

Repository: https://github.com/Arslan-web-Dev/fyp-data--meterial
