"""
leder_forsker_agent.py

Orchestrator-agent for replikasjon av Arnulf og Arnason (2026), «Det
epistemiske valget». Agenten bruker Anthropic Claude med tool use for å
koordinere embedding-henting, Quarto-rendering, kritikk fra en sekundær
rolle, og kontrollerte stopp-punkter for menneskelig godkjenning ved hvert
epistemisk valgpunkt.

Denne modulen oppfyller spesialnummerets fem agentkriterier:
    (i)   mottar mål formulert i naturlig språk        — argumenter til main()
    (ii)  bryter målet ned i deloppgaver               — Claude sin planlegging
    (iii) henter og kombinerer informasjon             — embedding-/Quarto-tools
    (iv)  kaller digitale verktøy                      — tool use-API
    (v)   utfører handlinger som blir veivalg          — kun etter godkjent
                                                         epistemisk valgpunkt

Kjøring:
    export ANTHROPIC_API_KEY=...
    export OPENAI_API_KEY=...
    export VOYAGE_API_KEY=...
    export GEMINI_API_KEY=...     # valgfri
    python leder_forsker_agent.py \\
        --goal "Replikér MLQ-STSR-analysen på vårt datasett" \\
        --data ../data/MLQ_lookup_table_full.xlsx \\
        --out runs/2026_replikasjon

Merk at `--data` peker på lookup-tabellen som inneholder ItemNumber og
ItemText. Bruk `scripts/add_mlq_items.py` for å bygge denne filen lokalt med
dine egne MLQ-spørsmålstekster (lookup-tabellen i Git inneholder ikke
ItemText, av lisenshensyn — se docs/mlq_licensing.md).
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from datetime import datetime, timezone

from anthropic import Anthropic  # pip install anthropic
from tools.embedding_tool import compute_embeddings
from tools.quarto_tool import run_quarto
from tools.critic_tool import critique
from tools.human_tool import request_human_approval


# Modell-identifikator som matcher artikkelens appendiks A.
ORCHESTRATOR_MODEL = "claude-sonnet-4-5"


# ------------------------- Verktøy-skjema for Claude -------------------------

TOOL_SCHEMAS = [
    {
        "name": "compute_embeddings",
        "description": (
            "Hent cosinus-likhets-estimater fra en embedding-modell. "
            "items_file kan være xlsx eller csv med kolonner ItemNumber og ItemText."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "items_file": {"type": "string", "description": "Lookup-fil med MLQ-spørsmål"},
                "model": {
                    "type": "string",
                    "enum": ["openai-large", "openai-small", "voyage-3", "apple-nl"],
                },
                "output_file": {"type": "string"},
            },
            "required": ["items_file", "model", "output_file"],
        },
    },
    {
        "name": "run_quarto",
        "description": "Render en .qmd-rapport og returner banen til output-filen.",
        "input_schema": {
            "type": "object",
            "properties": {
                "qmd_file": {"type": "string"},
                "params": {"type": "object"},
                "output_format": {"type": "string", "enum": ["pdf", "html"]},
            },
            "required": ["qmd_file"],
        },
    },
    {
        "name": "critique",
        "description": "Send et utkast til en sekundær LLM (Gemini) for kritikk.",
        "input_schema": {
            "type": "object",
            "properties": {
                "text": {"type": "string"},
                "focus": {"type": "string", "default": "metodologisk transparens"},
            },
            "required": ["text"],
        },
    },
    {
        "name": "request_human_approval",
        "description": (
            "Stopp og be om menneskelig godkjenning ved et epistemisk valgpunkt. "
            "Må kalles før agenten endrer arbeidets veivalg på et nytt nivå "
            "(etter polaritetsvalg, modellsekvens, nivåskifte osv.)."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "checkpoint_id": {
                    "type": "string",
                    "enum": [
                        "problem_scope",
                        "polarity_handling",
                        "model_sequence",
                        "level_shift",
                        "interpretation",
                        "verification",
                    ],
                },
                "summary": {
                    "type": "string",
                    "description": "Hva agenten foreslår, så mennesket kan svare informert.",
                },
            },
            "required": ["checkpoint_id", "summary"],
        },
    },
]


def dispatch_tool(name: str, inp: dict, log_file: str) -> dict:
    """Ruter et tool-call til riktig implementasjon."""
    if name == "compute_embeddings":
        return compute_embeddings(**inp)
    if name == "run_quarto":
        return run_quarto(**inp)
    if name == "critique":
        return critique(**inp)
    if name == "request_human_approval":
        return request_human_approval(**inp, log_file=log_file)
    return {"status": "error", "message": f"Ukjent verktøy: {name}"}


# ----------------------- Hoved-orkestrasjon -----------------------

SYSTEM_PROMPT = """\
Du er leder-forsker-agenten for replikasjon av Arnulf og Arnason (2026).

Din oppgave er å utføre den semantiske analysen av et MLQ-datasett ved å:

  1. Hente embeddings for spørsmålene
  2. Kjøre Quarto-rapporter som beregner aggregert, individnivå og bootstrap-analyse
  3. Be en sekundær rolle (Gemini) kritisere fortolkningen
  4. STOPPE for menneskelig godkjenning ved hvert epistemisk valgpunkt

De seks epistemiske valgpunktene er:
  - problem_scope:       Hva er det egentlige forskningsspørsmålet?
  - polarity_handling:   Hvordan skal LF og MBE-Passive behandles?
  - model_sequence:      Skal vi rapportere M1/M2/M3?
  - level_shift:         Skal vi gå fra aggregert til individnivå?
  - interpretation:      Er fortolkningen riktig?
  - verification:        Har et menneske kontrollert at koden gjorde det rette?

Du har frihet til å være proaktiv på utforskning, kode-generering og kritikk.
Du har IKKE frihet til å endre arbeidets veivalg på et nytt nivå (f.eks. fra
embeddings til M3-modeller, eller fra M3 til individnivå) uten først å kalle
request_human_approval på det relevante valgpunktet.

Når et valgpunkt er godkjent, skriv resultatet og gå videre. Når mennesket
forkaster eller justerer, juster planen din og spør på nytt.

Lever til slutt en kort prosa-oppsummering av hva som ble gjort, hvilke
beslutninger mennesket tok ved hvert valgpunkt, og hvilke filer som ble
produsert.
"""


def run_agent(goal: str, data_file: str, out_dir: str) -> None:
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    log_file = str(out_path / "agent_log.jsonl")

    client = Anthropic()
    messages = [{
        "role": "user",
        "content": f"Mål: {goal}\nData: {data_file}\nUtmappe: {out_dir}"
    }]

    iteration = 0
    while True:
        iteration += 1
        if iteration > 50:
            print("Stopper: nådd iterasjonstak.")
            break

        resp = client.messages.create(
            model=ORCHESTRATOR_MODEL,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TOOL_SCHEMAS,
            messages=messages,
        )

        if resp.stop_reason == "end_turn":
            final = "".join(b.text for b in resp.content if b.type == "text")
            (out_path / "agent_summary.md").write_text(final, encoding="utf-8")
            print("\n[ferdig] Oppsummering skrevet til agent_summary.md")
            break

        if resp.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": resp.content})
            tool_results = []
            for block in resp.content:
                if block.type != "tool_use":
                    continue
                result = dispatch_tool(block.name, block.input, log_file)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(result, ensure_ascii=False),
                })
            messages.append({"role": "user", "content": tool_results})
            continue

        print(f"Uventet stop_reason: {resp.stop_reason}. Avbryter.")
        break


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--goal", required=True)
    p.add_argument("--data", required=True,
                   help="Lookup-tabell (xlsx eller csv) med ItemNumber og ItemText")
    p.add_argument("--out", default="runs/default")
    args = p.parse_args()
    run_agent(args.goal, args.data, args.out)


if __name__ == "__main__":
    main()
