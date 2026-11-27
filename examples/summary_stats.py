"""Verify the four source exports and print descriptive statistics."""
# SPDX-License-Identifier: MIT

import csv
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path
from statistics import median

DATA = Path(__file__).resolve().parents[1] / "data"


def read_pair(stem, cox=False):
    with (DATA / f"{stem}.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames
        csv_rows = list(reader)
    document = json.loads((DATA / f"{stem}.json").read_text(encoding="utf-8"))
    rows = document["rows"]
    if len(csv_rows) != len(rows):
        raise ValueError(f"{stem}: different row counts")
    credits = {}
    if cox:
        transcription = document["transcription"]
        credits = {
            "original_source": document["source"],
            "transcription_credit": transcription["creator"],
            "transcription_source": transcription["url"],
            "transcription_license": transcription["license"],
            "transcription_changes": transcription["changes"],
        }
    for index, (csv_row, json_row) in enumerate(zip(csv_rows, rows), 1):
        expected = json_row | credits
        if None in csv_row or any(value is None for value in csv_row.values()):
            raise ValueError(f"{stem}: malformed CSV row {index}")
        for key in columns:
            value = expected.get(key)
            if csv_row[key] != ("" if value is None else str(value)):
                raise ValueError(f"{stem}: row {index}, field {key}: CSV/JSON mismatch")
    ids = {row["person_id"] for row in rows}
    if len(ids) != len(rows) or "" in ids:
        raise ValueError(f"{stem}: invalid or duplicate person_id")
    print(f"{stem}.csv: {len(csv_rows)} records, {len(columns)} columns")
    print(f"{stem}.json: {len(rows)} rows, {len(set().union(*(r.keys() for r in rows)))} distinct row keys")
    print("  CSV/JSON shared fields and row order agree.")
    return rows, ids


def distribution(rows, key):
    counts = Counter(row[key] for row in rows)
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))


def number_summary(rows, key):
    values = [Decimal(str(row[key])) for row in rows if row.get(key) is not None]
    print(f"{key}: n={len(values)}, min={min(values)}, median={median(values)}, max={max(values)}")


def main():
    atlas, atlas_ids = read_pair("fermatmind-history-personality-atlas")
    cox, cox_ids = read_pair("cox-1926-tables-12a-12b", cox=True)
    print(f"Shared person_id: {len(atlas_ids & cox_ids)}; atlas only: {len(atlas_ids - cox_ids)}; Cox only: {len(cox_ids - atlas_ids)}")
    types = distribution(atlas, "biographical_mbti")
    print(f"Editorial labels ({len(types)}): {types}")
    n_count = sum(count for code, count in types.items() if code[1] == "N")
    print(f"Editorial N labels: {n_count}/{len(atlas)} ({n_count / len(atlas):.1%})")
    print(f"Atlas fields (en): {distribution(atlas, 'field_en')}")
    print(f"Atlas regions (en): {distribution(atlas, 'region_en')}")
    eras = distribution(atlas, "era_en")
    print(f"Atlas era labels (en): {len(eras)} distinct; most frequent: {dict(list(eras.items())[:5])}")
    print(f"Cox tables: {distribution(cox, 'table')}")
    for key in ("ai", "aii", "childhood_corrected", "youth_corrected"):
        number_summary(cox, key)
    print(f"Corrected youth estimate exceeds raw AII: {sum(r['youth_corrected'] > r['aii'] for r in cox)}/{len(cox)}")
    print(f"Cox rows with identity notes: {sum(bool(r.get('identity_note')) for r in cox)}")


if __name__ == "__main__":
    main()
