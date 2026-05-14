"""
Menneske-i-loopen-verktøy. Stopper agenten ved et epistemisk valgpunkt og
venter på at en menneskelig forsker tar en beslutning.

I CLI-modus: skriver spørsmålet til terminalen og leser tilbakemelding via stdin.
I script-modus: kan konfigureres til å skrive til en fil og vente på endring.
"""
from __future__ import annotations
import yaml
from pathlib import Path
from datetime import datetime, timezone
import json
import sys


CHECKPOINTS_FILE = Path(__file__).parent.parent / "checkpoints" / "checkpoints.yaml"


def request_human_approval(
    checkpoint_id: str,
    summary: str,
    log_file: str | None = None,
) -> dict:
    """
    Stopp og be om godkjenning fra menneske ved et navngitt valgpunkt.
    Returnerer mennesket-beslutningen som strukturerte data.
    """
    cp = _load_checkpoint(checkpoint_id)
    if cp is None:
        return {"status": "error", "message": f"Ukjent valgpunkt: {checkpoint_id}"}

    print("\n" + "=" * 70)
    print(f"EPISTEMISK VALGPUNKT: {cp['navn'].upper()}")
    print("=" * 70)
    print(f"\n{cp['spørsmål'].strip()}\n")
    print("Agentens oppsummering:")
    print(f"  {summary}\n")
    print("Forhåndsdefinerte alternativer:")
    for i, alt in enumerate(cp["default_alternativer"], 1):
        print(f"  {i}. {alt}")
    print("  (eller skriv ditt eget svar)")

    print(f"\nDitt svar (påkrevd input: {cp['påkrevd_input']}): ", end="")
    sys.stdout.flush()
    decision = sys.stdin.readline().strip()

    record = {
        "status": "ok",
        "checkpoint_id": checkpoint_id,
        "checkpoint_navn": cp["navn"],
        "summary_received": summary,
        "human_decision": decision,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    if log_file:
        _append_log(record, Path(log_file))
    return record


def _load_checkpoint(cid: str) -> dict | None:
    with CHECKPOINTS_FILE.open() as f:
        items = yaml.safe_load(f)
    for item in items:
        if item["id"] == cid:
            return item
    return None


def _append_log(record: dict, log_file: Path) -> None:
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with log_file.open("a") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
