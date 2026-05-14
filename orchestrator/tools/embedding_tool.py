"""
Embedding-verktøy for leder-forsker-agenten.

Henter cosinus-likhets-estimater fra én av fire embedding-modeller for et sett
av MLQ-spørsmålstekster. Resultatet returneres som en lang-format CSV som
Quarto-pipelinen kan bruke direkte.
"""
from __future__ import annotations
from pathlib import Path
import csv
import os
from typing import Literal

ModelName = Literal["openai-large", "openai-small", "voyage-3", "apple-nl"]


def compute_embeddings(
    items_file: str,
    model: ModelName,
    output_file: str,
) -> dict:
    """
    Hent embeddings for alle MLQ-spørsmål i `items_file` og beregn cosinus-
    likhet for alle 990 unike par. Skriv resultatet til `output_file`.

    Returnerer et oppsummeringsobjekt med statistikk om kjøringen.

    Implementasjonsnotat: Skissen kaller her ut til OpenAI/Voyage SDK.
    Ekte API-kall gjøres bare hvis miljøvariabler for nøkler er satt.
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
    _write_pairs(pairs, output_file, model_label=model)

    return {
        "model": model,
        "n_items": len(items),
        "n_pairs": len(pairs),
        "output_file": str(output_file),
    }


def _load_items(path: Path) -> dict[str, str]:
    """Les MLQ-spørsmål fra lookup-tabell. Returnerer {item_id: tekst}."""
    items = {}
    with path.open() as f:
        reader = csv.DictReader(f)
        for row in reader:
            items[row["ItemNumber"]] = row["ItemText"]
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
        "Apple NL krever lokalt Xcode-verktøy. Se data/apple_nl_README.md."
    )


def _all_pairs_cosine(emb: dict[str, list[float]]) -> list[tuple[str, str, float]]:
    import numpy as np
    items = list(emb.items())
    pairs = []
    for i, (k_i, v_i) in enumerate(items):
        v_i = np.array(v_i)
        n_i = np.linalg.norm(v_i)
        for k_j, v_j in items[i + 1 :]:
            v_j = np.array(v_j)
            cos = float(np.dot(v_i, v_j) / (n_i * np.linalg.norm(v_j)))
            pairs.append((k_i, k_j, cos))
    return pairs


def _write_pairs(pairs, output_file: Path, model_label: str) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_i", "item_j", model_label])
        for i, j, c in pairs:
            w.writerow([i, j, f"{c:.6f}"])
