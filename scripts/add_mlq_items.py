#!/usr/bin/env python3
"""
add_mlq_items.py

Hjelpeskript for å legge til MLQ-spørsmålstekstene i lookup-tabellen.

MLQ (Multifactor Leadership Questionnaire) er kommersielt lisensiert av
Mind Garden. Det offentlige repoet inneholder derfor en lookup-tabell uten
spørsmålstekstene (`data/MLQ_lookup_table.xlsx` har kolonner ItemScaleID,
ItemNumber og Construct, men ikke ItemText). For å kjøre embedding-uttrekk
og full analyse må du ha en gyldig MLQ-lisens og selv supplere
spørsmålstekstene.

Bruk:
    python scripts/add_mlq_items.py path/til/mine_mlq_items.csv

Inndatafilen må være en CSV med to kolonner: ItemNumber, ItemText.
Eksempel:

    ItemNumber,ItemText
    Item1,Provides me with assistance in exchange for my efforts
    Item2,Re-examines critical assumptions to question whether they are
    ...

Skriptet leser den eksisterende lookup-tabellen, fletter inn ItemText for
hver ItemNumber, og lagrer den oppdaterte versjonen. Den oppdaterte filen
*må ikke commitea til Git* — den inneholder Mind Gardens copyright-
beskyttede materiale.
"""
from __future__ import annotations
import argparse
import csv
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    sys.exit("Trenger openpyxl. Kjør: pip install openpyxl")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("items_csv", type=Path,
                   help="CSV med kolonner ItemNumber og ItemText")
    p.add_argument("--lookup", type=Path,
                   default=Path("data/MLQ_lookup_table.xlsx"),
                   help="Lookup-tabell (default: data/MLQ_lookup_table.xlsx)")
    p.add_argument("--out", type=Path,
                   default=Path("data/MLQ_lookup_table_full.xlsx"),
                   help="Output (default: data/MLQ_lookup_table_full.xlsx)")
    args = p.parse_args()

    if not args.items_csv.exists():
        sys.exit(f"Fant ikke CSV: {args.items_csv}")
    if not args.lookup.exists():
        sys.exit(f"Fant ikke lookup: {args.lookup}")

    # Les brukerens ItemText-mapping
    item_text = {}
    with args.items_csv.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not {"ItemNumber", "ItemText"}.issubset(reader.fieldnames or []):
            sys.exit("CSV må ha kolonnene ItemNumber og ItemText.")
        for row in reader:
            item_text[row["ItemNumber"].strip()] = row["ItemText"].strip()

    if len(item_text) < 45:
        print(f"ADVARSEL: Bare {len(item_text)} av forventede 45 spørsmål "
              f"er oppgitt i CSV-en. Pipelinen vil feile uten alle 45.",
              file=sys.stderr)

    # Les eksisterende lookup
    wb = openpyxl.load_workbook(args.lookup)
    ws = wb.active
    header = [c.value for c in ws[1]]
    if "ItemNumber" not in header:
        sys.exit(f"Lookup-tabellen mangler ItemNumber-kolonne.")

    item_number_col = header.index("ItemNumber") + 1
    if "ItemText" in header:
        item_text_col = header.index("ItemText") + 1
    else:
        item_text_col = len(header) + 1
        ws.cell(row=1, column=item_text_col, value="ItemText")

    filled = 0
    for row in range(2, ws.max_row + 1):
        item_num = ws.cell(row=row, column=item_number_col).value
        if item_num in item_text:
            ws.cell(row=row, column=item_text_col, value=item_text[item_num])
            filled += 1

    args.out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(args.out)
    print(f"Skrev {args.out}: {filled} spørsmål fylt inn.")
    print()
    print("MERK: Denne filen inneholder Mind Gardens copyright-beskyttede")
    print("spørsmålstekster og skal IKKE commitea til Git eller deles")
    print("offentlig. Den er fanget av .gitignore.")


if __name__ == "__main__":
    main()
