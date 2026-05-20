"""
Embedding-verktøy for leder-forsker-agenten.

Henter cosinus-likhets-estimater fra én av fire embedding-modeller for et sett
av MLQ-spørsmålstekster. Resultatet skrives som en lang-format-fil med
kolonnenavn som matcher Quarto-pipelinen (`Item1`, `Item2`, og modellnavn med
samme stavemåte som i `data/MLQ_semantic_values.xlsx`).

Krav til input:
  Items-filen må ha kolonnene `ItemNumber` (f.eks. Item1, Item2, ...) og
  `ItemText`. Begge xlsx og csv støttes. Hvis du henter MLQ-tekster fra en
  lisensiert kilde, se `scripts/add_mlq_items.py` for å bygge en gyldig fil.
"""
from __future__ import annotations
from pathlib import Path
import csv
import os
from typing import Literal

ModelName = Literal["openai-large", "openai-small", "voyage-3", "apple-nl"]

# Mapping fra interne nøkler til kolonnenavn i Quarto-pipelinen
QUARTO_COLUMN = {
    "openai-large": "OpenAIlarge",
    "openai-small": "OpenAISmall",
    "voyage-3":     "VoyageAI",
    "apple-nl":     "Apple_NL",
}


def compute_embeddings(
    items_file: str,
    model: ModelName,
    output_file: str,
) -> dict:
    """
    Hent embeddings for alle MLQ-spørsmål i `items_file` og beregn cosinus-
    likhet for alle unike par. Skriv resultatet til `output_file`.

    `items_file` kan være enten en .xlsx (f.eks. ditt utfylte
    `data/MLQ_lookup_table_full.xlsx`) eller en .csv med kolonnene
    ItemNumber og ItemText.

    Returnerer et oppsummeringsobjekt med statistikk om kjøringen.
    """
    items_file = Path(items_file)
    output_file = Path(output_file)
    items = _load_items(items_file)

    if model.startswith("openai"):
        emb = _openai_embeddings(items, variant=model.split("-", 1)[1])
    elif model == "voyage-3":
        emb = _voyage_embeddings(items)
    elif model == "apple-nl":
        emb = _apple_nl_embeddings(items)
    else:
        raise ValueError(f"Ukjent modell: {model}")

    pairs = _all_pairs_cosine(emb)
    _write_pairs(pairs, output_file, model_label=QUARTO_COLUMN[model])

    return {
        "model": model,
        "n_items": len(items),
        "n_pairs": len(pairs),
        "output_file": str(output_file),
        "output_columns": ["Item1", "Item2", QUARTO_COLUMN[model]],
    }


def _load_items(path: Path) -> dict[str, str]:
    """Les MLQ-spørsmål fra xlsx eller csv. Returnerer {item_id: tekst}."""
    suffix = path.suffix.lower()
    if suffix in (".xlsx", ".xls"):
        return _load_items_xlsx(path)
    return _load_items_csv(path)


def _load_items_csv(path: Path) -> dict[str, str]:
    items = {}
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not {"ItemNumber", "ItemText"}.issubset(reader.fieldnames or []):
            raise ValueError(
                f"{path} må ha kolonnene ItemNumber og ItemText"
            )
        for row in reader:
            items[row["ItemNumber"].strip()] = row["ItemText"].strip()
    return items


def _load_items_xlsx(path: Path) -> dict[str, str]:
    try:
        import openpyxl  # type: ignore
    except ImportError:
        raise ImportError("openpyxl trengs for å lese xlsx. pip install openpyxl")
    wb = openpyxl.load_workbook(path, read_only=True)
    ws = wb.active
    header = [c.value for c in next(ws.iter_rows(max_row=1))]
    if "ItemNumber" not in header or "ItemText" not in header:
        raise ValueError(
            f"{path} må ha kolonnene ItemNumber og ItemText "
            f"(funnet: {header}). Bruk scripts/add_mlq_items.py for å "
            f"legge til ItemText i lookup-tabellen først."
        )
    inum_idx = header.index("ItemNumber")
    itxt_idx = header.index("ItemText")
    items = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        item_num = row[inum_idx]
        item_txt = row[itxt_idx]
        if item_num and item_txt:
            items[str(item_num).strip()] = str(item_txt).strip()
    return items


def _openai_embeddings(items: dict[str, str], variant: str) -> dict[str, list[float]]:
    """Kall OpenAI API. Krever OPENAI_API_KEY i miljøet."""
    from openai import OpenAI  # type: ignore
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    model_id = "text-embedding-3-large" if variant == "large" else "text-embedding-3-small"
    out = {}
    for k, text in items.items():
        resp = client.embeddings.create(model=model_id, input=text)
        out[k] = resp.data[0].embedding
    return out


def _voyage_embeddings(items: dict[str, str]) -> dict[str, list[float]]:
    """Kall Voyage.ai API. Krever VOYAGE_API_KEY i miljøet."""
    import voyageai  # type: ignore
    vo = voyageai.Client(api_key=os.environ["VOYAGE_API_KEY"])
    out = {}
    for k, text in items.items():
        result = vo.embed([text], model="voyage-3", input_type="document")
        out[k] = result.embeddings[0]
    return out


def _apple_nl_embeddings(items: dict[str, str]) -> dict[str, list[float]]:
    """Apple Natural Language framework er Mac-spesifikt og forutsetter
    et lokalt CLI-verktøy. Implementeres av brukeren som ønsker dette."""
    raise NotImplementedError(
        "Apple NL krever lokalt Xcode-verktøy. Se data/README.md."
    )


def _all_pairs_cosine(emb: dict[str, list[float]]) -> list[tuple[str, str, float]]:
    """Beregn cosinus-likhet for alle unike par, sortert numerisk."""
    import numpy as np
    # Sorter på ItemNumber-rekkefølge (Item1, Item2, ..., Item45)
    items = sorted(emb.items(), key=lambda kv: int(kv[0].replace("Item", "")))
    pairs = []
    for i, (k_i, v_i) in enumerate(items):
        v_i = np.array(v_i)
        n_i = np.linalg.norm(v_i)
        for k_j, v_j in items[i + 1:]:
            v_j = np.array(v_j)
            cos = float(np.dot(v_i, v_j) / (n_i * np.linalg.norm(v_j)))
            pairs.append((k_i, k_j, cos))
    return pairs


def _write_pairs(pairs, output_file: Path, model_label: str) -> None:
    """Skriv lang-format-CSV med kolonnenavn som matcher Quarto-pipelinen."""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Item1", "Item2", model_label])
        for i, j, c in pairs:
            w.writerow([i, j, f"{c:.6f}"])
