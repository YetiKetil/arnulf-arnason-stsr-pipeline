#!/usr/bin/env bash
#
# SETUP_GITHUB.sh — bygger Git-historikken og laster opp til GitHub.
#
# Kjøres på din Mac, i din Terminal. Den flytter først prosjektet ut av
# OneDrive (fordi OneDrive synkronisering kolliderer med Git sin
# objekt-håndtering), initialiserer Git, og laster opp via gh CLI.
#
# Forutsetninger:
#   - git installert (kommer med Xcode Command Line Tools)
#   - gh CLI installert og innlogget (`brew install gh` deretter `gh auth login`)
#   - du har en GitHub-konto
#
# Kjør slik:
#   chmod +x SETUP_GITHUB.sh
#   ./SETUP_GITHUB.sh

set -euo pipefail

# ============== Konfigurasjon ==============
REPO_NAME="arnulf-arnason-stsr-pipeline"
DEST_PARENT="$HOME/code"
DEST="$DEST_PARENT/$REPO_NAME"
ONEDRIVE_SOURCE="$HOME/Library/CloudStorage/OneDrive-BINorwegianBusinessSchool(BIEDU)/BI Artikler/MAGMA artikkel om agenter/$REPO_NAME"
VISIBILITY="public"       # endre til "private" hvis ønskelig
DESCRIPTION="Replikasjons-arkiv for Arnulf og Arnason (2026), 'Å stå på skuldrene til dverger', MAGMA 03/2026."

# ============== Sjekker ==============
echo ">> Sjekker forutsetninger..."
command -v git >/dev/null || { echo "Trenger git. Kjør: xcode-select --install"; exit 1; }
command -v gh  >/dev/null || { echo "Trenger gh CLI. Kjør: brew install gh && gh auth login"; exit 1; }
gh auth status >/dev/null 2>&1 || { echo "gh er ikke innlogget. Kjør: gh auth login"; exit 1; }

if [[ ! -d "$ONEDRIVE_SOURCE" ]]; then
  echo "Fant ikke kildemappen: $ONEDRIVE_SOURCE"
  exit 1
fi

# ============== Kopier ut av OneDrive ==============
echo ">> Kopierer til $DEST (utenfor OneDrive)..."
mkdir -p "$DEST_PARENT"
if [[ -d "$DEST" ]]; then
  echo "   $DEST finnes allerede. Slett den og prøv på nytt, eller endre DEST i scriptet."
  exit 1
fi

# rsync utelater den ev. ødelagte .git fra OneDrive-mappa
rsync -a --exclude='.git' --exclude='.DS_Store' --exclude='runs/*' \
  "$ONEDRIVE_SOURCE/" "$DEST/"

# ============== Git init ==============
cd "$DEST"
echo ">> Initialiserer Git..."
git init -b main
git config user.email "jan.k.arnulf@bi.no"
git config user.name "Jan Ketil Arnulf"

git add -A
git commit -m "Initial commit: replikasjons-arkiv for MAGMA 03/2026

- Datasett (MLQ, 1823 anonymiserte responser)
- Quarto-analyse-pipeline (R, norsk output)
- Leder-forsker-agent (Python, Anthropic SDK + tool use)
- Komplette chat-logger (Claude, Copilot)
- Prompts og revisjonshistorikk
- Appendiks A skeleton for modellversjoner"

# ============== GitHub-opprettelse + push ==============
echo ">> Oppretter GitHub-repo og pusher..."
gh repo create "$REPO_NAME" \
  --"$VISIBILITY" \
  --description "$DESCRIPTION" \
  --source=. \
  --remote=origin \
  --push

echo ""
echo "============================================================"
echo "Ferdig. Repoet ligger på:"
echo "  Lokalt:  $DEST"
echo "  GitHub:  https://github.com/$(gh api user --jq .login)/$REPO_NAME"
echo "============================================================"
echo ""
echo "Neste skritt:"
echo "  1. Fyll inn modellversjoner i docs/appendix_A_modellversjoner.md"
echo "  2. Oppdater README-en til å peke på riktig GitHub-URL"
echo "  3. Commit og push: git add -A && git commit -m 'Fyll inn modellversjoner' && git push"
