"""
Quarto-verktøy for leder-forsker-agenten.

Renderer en Quarto-rapport med valgfrie parametre, returnerer banen til
output-filen og en kort oppsummering av hva rapporten produserte.
"""
from __future__ import annotations
from pathlib import Path
import subprocess
import json
import shlex


def run_quarto(
    qmd_file: str,
    params: dict | None = None,
    output_format: str = "pdf",
) -> dict:
    """
    Kjør `quarto render` på en .qmd-fil. Returner et dict med:
      - status: "ok" eller "error"
      - output_file: bane til generert PDF/HTML
      - log: kjørelogg
    """
    qmd_path = Path(qmd_file)
    if not qmd_path.exists():
        return {"status": "error", "message": f"Fil ikke funnet: {qmd_file}"}

    cmd = ["quarto", "render", str(qmd_path), "--to", output_format]
    if params:
        for k, v in params.items():
            cmd.extend(["-P", f"{k}:{v}"])

    proc = subprocess.run(cmd, capture_output=True, text=True)
    output_path = qmd_path.with_suffix(f".{output_format}")
    return {
        "status": "ok" if proc.returncode == 0 else "error",
        "output_file": str(output_path) if output_path.exists() else None,
        "stdout": proc.stdout[-2000:],  # avkortet
        "stderr": proc.stderr[-2000:],
        "command": shlex.join(cmd),
    }
