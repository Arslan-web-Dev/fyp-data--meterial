#!/usr/bin/env python3
"""Validate and optionally merge the 20 CSV parts of the Punjab scenario dataset.

Example:
    python scripts/merge_dataset_parts.py --input-dir ./data/synthetic --output ./data/processed/punjab_all.csv

Validation only:
    python scripts/merge_dataset_parts.py --input-dir ./data/synthetic --validate-only
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate and merge the numbered Punjab dataset CSV parts."
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        required=True,
        help="Directory containing Punjab_Dataset_Part_XX_of_20.csv files.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("Punjab_Full_Dataset.csv"),
        help="Output CSV path (ignored when --validate-only is used).",
    )
    parser.add_argument(
        "--parts",
        type=int,
        default=20,
        help="Expected number of numbered parts (default: 20).",
    )
    parser.add_argument(
        "--expected-data-rows",
        type=int,
        default=1_748_000,
        help="Expected total data rows, excluding headers (default: 1748000).",
    )
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Check all parts without writing a combined CSV.",
    )
    return parser.parse_args()


def part_path(input_dir: Path, index: int, total: int) -> Path:
    return input_dir / f"Punjab_Dataset_Part_{index:02d}_of_{total}.csv"


def validate_and_merge(args: argparse.Namespace) -> int:
    if args.parts < 1:
        raise ValueError("--parts must be at least 1")
    if args.expected_data_rows < 0:
        raise ValueError("--expected-data-rows cannot be negative")
    if not args.input_dir.is_dir():
        raise FileNotFoundError(f"Input directory does not exist: {args.input_dir}")

    paths = [part_path(args.input_dir, i, args.parts) for i in range(1, args.parts + 1)]
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing dataset part(s):\n" + "\n".join(missing))

    reference_header: list[str] | None = None
    total_rows = 0

    output_handle = None
    writer = None
    try:
        if not args.validate_only:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            output_handle = args.output.open("w", encoding="utf-8", newline="")
            writer = csv.writer(output_handle)

        for index, path in enumerate(paths, start=1):
            part_rows = 0
            with path.open("r", encoding="utf-8-sig", newline="") as source:
                reader = csv.reader(source)
                try:
                    header = next(reader)
                except StopIteration as exc:
                    raise ValueError(f"Part {index} is empty: {path}") from exc

                if not header or any(not name.strip() for name in header):
                    raise ValueError(f"Part {index} has an empty or invalid header: {path}")

                if reference_header is None:
                    reference_header = header
                    if writer is not None:
                        writer.writerow(header)
                elif header != reference_header:
                    raise ValueError(
                        f"Header mismatch in part {index}: {path.name}. "
                        "All parts must have exactly the same columns in the same order."
                    )

                for row in reader:
                    if len(row) != len(reference_header):
                        raise ValueError(
                            f"Column count mismatch in {path.name}, data row {part_rows + 1}: "
                            f"expected {len(reference_header)}, found {len(row)}."
                        )
                    if writer is not None:
                        writer.writerow(row)
                    part_rows += 1

            total_rows += part_rows
            print(f"[OK] {path.name}: {part_rows:,} data rows")

    finally:
        if output_handle is not None:
            output_handle.close()

    if total_rows != args.expected_data_rows:
        raise ValueError(
            f"Total row count mismatch: expected {args.expected_data_rows:,}, "
            f"found {total_rows:,}."
        )

    print(f"Validated {args.parts} parts and {total_rows:,} data rows.")
    if not args.validate_only:
        print(f"Combined CSV written to: {args.output}")
    return 0


def main() -> int:
    args = parse_args()
    try:
        return validate_and_merge(args)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
