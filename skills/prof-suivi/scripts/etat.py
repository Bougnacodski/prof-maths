#!/usr/bin/env python3
"""Résume l'état du chantier de révision à partir du journal.

Usage :
  etat.py --chantier <dossier du chantier> [--depuis <jours>] [--aujourdhui AAAA-MM-JJ]

Lit journal/AAAA-MM-JJ.md (en-tête : date, duree_min, blocs) et journal/difficultes.md.
N'utilise que la bibliothèque standard de Python.
"""

import argparse
import datetime as dt
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RE_ENTREE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")
RE_DIFF = re.compile(r"^- (~~)?(\d{4}-\d{2}-\d{2}) · ([^·]+) · ([^·]+) · ([^·]+) · (.+?)(~~.*)?$")


def lire_entete(texte: str) -> dict:
    """Lit un en-tête simple « clé: valeur » entre deux lignes ---."""
    if not texte.startswith("---"):
        return {}
    fin = texte.find("\n---", 3)
    if fin == -1:
        return {}
    entete = {}
    for ligne in texte[3:fin].splitlines():
        if ":" in ligne:
            cle, valeur = ligne.split(":", 1)
            entete[cle.strip()] = valeur.strip()
    return entete


def lire_seances(journal: Path) -> list[dict]:
    seances = []
    for f in sorted(journal.glob("*.md")):
        if not RE_ENTREE.match(f.name):
            continue
        e = lire_entete(f.read_text(encoding="utf-8"))
        try:
            date = dt.date.fromisoformat(e.get("date", f.stem))
        except ValueError:
            print(f"Attention : date illisible dans {f.name}", file=sys.stderr)
            continue
        try:
            duree = int(e.get("duree_min", "0") or 0)
        except ValueError:
            duree = 0
            print(f"Attention : duree_min illisible dans {f.name}", file=sys.stderr)
        blocs = [b.strip() for b in e.get("blocs", "").split(",") if b.strip()]
        seances.append({"date": date, "duree": duree, "blocs": blocs, "fichier": f.name})
    return seances


def lire_difficultes(fichier: Path) -> list[dict]:
    if not fichier.exists():
        return []
    res = []
    for ligne in fichier.read_text(encoding="utf-8").splitlines():
        m = RE_DIFF.match(ligne.strip())
        if not m:
            continue
        res.append({
            "reglee": bool(m.group(1)),
            "date": dt.date.fromisoformat(m.group(2)),
            "bloc": m.group(3).strip(),
            "sujet": m.group(4).strip().lower(),
            "nature": m.group(5).strip(),
            "detail": m.group(6).strip(),
        })
    return res


def lundi(d: dt.date) -> dt.date:
    return d - dt.timedelta(days=d.weekday())


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--chantier", default=".", help="dossier du chantier (défaut : .)")
    p.add_argument("--depuis", type=int, default=None, help="ne considérer que les N derniers jours")
    p.add_argument("--aujourdhui", default=None, help="date de référence (tests)")
    a = p.parse_args()

    racine = Path(a.chantier)
    journal = racine / "journal"
    if not journal.is_dir():
        print(f"Pas de dossier journal/ dans {racine.resolve()} : chantier vide ou mauvais dossier.")
        return 1
    auj = dt.date.fromisoformat(a.aujourdhui) if a.aujourdhui else dt.date.today()
    debut = auj - dt.timedelta(days=a.depuis) if a.depuis else dt.date.min

    seances = [s for s in lire_seances(journal) if s["date"] >= debut]
    diffs = lire_difficultes(journal / "difficultes.md")

    periode = f"sur les {a.depuis} derniers jours" if a.depuis else "depuis le début"
    print(f"# État du chantier au {auj.isoformat()} ({periode})\n")

    if not seances:
        print("Aucune séance enregistrée sur la période.")
    else:
        der = seances[-1]
        print(f"Dernière séance : {der['date']} ({der['fichier']}), {der['duree']} min, "
              f"blocs {', '.join(der['blocs']) or 'non précisés'}")
        total = sum(s["duree"] for s in seances)
        print(f"Séances : {len(seances)} · temps total : {total // 60} h {total % 60:02d}\n")

        par_semaine = defaultdict(int)
        for s in seances:
            par_semaine[lundi(s["date"])] += s["duree"]
        print("## Heures par semaine")
        for sem in sorted(par_semaine)[-8:]:
            m = par_semaine[sem]
            print(f"- semaine du {sem} : {m / 60:.1f} h")

        par_bloc = Counter()
        for s in seances:
            for b in s["blocs"]:
                par_bloc[b] += s["duree"] / max(len(s["blocs"]), 1)
        print("\n## Temps par bloc")
        for b in sorted(par_bloc):
            print(f"- {b} : {par_bloc[b] / 60:.1f} h")

    ouvertes = [d for d in diffs if not d["reglee"]]
    print(f"\n## Difficultés ouvertes : {len(ouvertes)} "
          f"(réglées : {sum(d['reglee'] for d in diffs)})")
    recurrentes = {s: n for s, n in Counter(d["sujet"] for d in diffs).items() if n >= 2}
    for d in sorted(ouvertes, key=lambda d: d["date"]):
        age = (auj - d["date"]).days
        marques = []
        if d["sujet"] in recurrentes:
            marques.append(f"récurrente ×{recurrentes[d['sujet']]}")
        if age > 14:
            marques.append(f"non revue depuis {age} j")
        suffixe = f"  [{', '.join(marques)}]" if marques else ""
        print(f"- {d['date']} · {d['bloc']} · {d['sujet']} · {d['nature']}{suffixe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
