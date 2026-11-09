#!/usr/bin/env bash
# Valide toutes les skills du dépôt : format Agent Skills et compilation des scripts.
set -euo pipefail
racine="$(cd "$(dirname "$0")/.." && pwd)"
statut=0

if command -v agentskills >/dev/null 2>&1; then
  validateur=(agentskills validate)
elif command -v skills-ref >/dev/null 2>&1; then
  validateur=(skills-ref validate)
else
  echo "Validateur introuvable : pip install skills-ref" >&2
  exit 2
fi

for skill in "$racine"/skills/*/; do
  nom="$(basename "$skill")"
  if ! "${validateur[@]}" "$skill" >/dev/null; then
    echo "ÉCHEC  $nom"
    "${validateur[@]}" "$skill" || true
    statut=1
    continue
  fi
  lignes=$(wc -l < "$skill/SKILL.md")
  if [ "$lignes" -gt 500 ]; then
    echo "ÉCHEC  $nom : SKILL.md fait $lignes lignes (maximum recommandé : 500)"
    statut=1
    continue
  fi
  if [ -d "$skill/scripts" ]; then
    for f in "$skill"/scripts/*.py; do
      [ -e "$f" ] || continue
      python3 -m py_compile "$f" || { echo "ÉCHEC  $nom : $(basename "$f") ne compile pas"; statut=1; }
    done
  fi
  echo "OK     $nom ($lignes lignes)"
done

exit $statut
