"""
Kritikk-verktøy. Sender et tekstutkast eller resultat-sammendrag til en
sekundær LLM (her: Google Gemini) og returnerer kritikken som tekst.

Designet er bevisst minimalt — kritikken er ikke en autoritativ vurdering, men
en alternativ stemme som agenten kan reorientere mot. Mennesket avgjør hva
som veier mest.
"""
from __future__ import annotations
import os


# Modell-identifikator som matcher det som er oppgitt i artikkelens
# appendiks A. Endre dette hvis du bruker en annen Gemini-versjon.
GEMINI_MODEL = "gemini-3-pro"


def critique(text: str, focus: str = "metodologisk transparens") -> dict:
    """
    Spør en kritisk LLM-rolle om å peke på svakheter i et utkast.
    Returnerer kritikken som tekst, sammen med metadata om kallet.
    """
    try:
        import google.generativeai as genai  # type: ignore
    except ImportError:
        return {"status": "skipped", "reason": "google-generativeai ikke installert"}

    if "GEMINI_API_KEY" not in os.environ:
        return {"status": "skipped", "reason": "GEMINI_API_KEY mangler"}

    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    model = genai.GenerativeModel(GEMINI_MODEL)
    prompt = (
        "Du er kritisk fagfelle for et hybrid forskerteam. Les utkastet under "
        "og pek på de tre viktigste svakhetene i det, sett fra perspektivet "
        f"{focus}. Hold det kort og konkret. Ikke godkjenn — kritiser.\n\n"
        f"---\n{text}\n---"
    )
    resp = model.generate_content(prompt)
    return {"status": "ok", "critique": resp.text, "model": GEMINI_MODEL}
