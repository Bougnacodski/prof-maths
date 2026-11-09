#!/usr/bin/env python3
"""Indexe le corpus PDF de l'élève et y cherche des passages.

Usage (depuis le dossier du chantier) :
  corpus.py indexer   [--chantier .]                   extrait le texte de chaque PDF, page par page
  corpus.py chercher  <mots…> [--doc motif] [--bloc B1] [-n 10] [--chantier .]
  corpus.py page      <fichier.pdf> <numéro> [--chantier .]   affiche le texte d'une page
  corpus.py liste     [--chantier .]                   liste les documents et leurs métadonnées

Fichiers produits :
  corpus/index.yaml   métadonnées des documents (versionné ; titre, type, blocs, corrige, notes
                      sont à compléter et sont conservés d'une indexation à l'autre)
  .index/pages.jsonl  texte de chaque page (non versionné, régénérable)

Dépendance : pdftotext (paquet poppler-utils). Bibliothèque standard de Python uniquement.
Une recherche entre guillemets cherche l'expression exacte : corpus.py chercher '"suite de Cauchy"'
"""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

CHAMPS_MANUELS = ["titre", "type", "blocs", "corrige", "notes"]
DEFAUTS = {"titre": "", "type": "", "blocs": [], "corrige": False, "notes": ""}


# ---------- index.yaml (sous-ensemble YAML : valeurs écrites en JSON) ----------

def lire_index(chemin: Path) -> list[dict]:
    if not chemin.exists():
        return []
    docs, courant = [], None
    for n, ligne in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
        if not ligne.strip() or ligne.lstrip().startswith("#") or ligne.strip() == "documents:":
            continue
        m = re.match(r"^\s*(-\s+)?([a-z_]+):\s*(.*)$", ligne)
        if not m:
            sys.exit(f"{chemin}:{n} : ligne illisible : {ligne!r}")
        nouveau, cle, brut = m.group(1), m.group(2), m.group(3).split("  #")[0].strip()
        if nouveau:
            courant = {}
            docs.append(courant)
        if courant is None:
            sys.exit(f"{chemin}:{n} : champ hors d'une entrée de document")
        try:
            courant[cle] = json.loads(brut) if brut else ""
        except json.JSONDecodeError:
            courant[cle] = brut  # valeur simple non guillemetée, tolérée
    return docs


def ecrire_index(chemin: Path, docs: list[dict]) -> None:
    lignes = [
        "# Index du corpus : produit par prof-bibliotheque (corpus.py indexer).",
        "# Compléter titre, type (cours, exercices, sujet, manuel, revue), blocs (B0 à B9),",
        "# corrige (true si le document contient des corrigés) et notes. Ces champs sont conservés.",
        "documents:",
    ]
    for d in docs:
        lignes.append(f"  - fichier: {json.dumps(d['fichier'], ensure_ascii=False)}")
        for cle in CHAMPS_MANUELS + ["pages", "texte", "empreinte"]:
            if cle in d:
                lignes.append(f"    {cle}: {json.dumps(d[cle], ensure_ascii=False)}")
    chemin.write_text("\n".join(lignes) + "\n", encoding="utf-8")


# ---------- extraction ----------

def empreinte(f: Path) -> str:
    h = hashlib.sha1()
    with f.open("rb") as fh:
        for bloc in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()[:12]


def pages_pdf(f: Path) -> list[str]:
    r = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(f), "-"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "pdftotext a échoué")
    pages = r.stdout.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def indexer(racine: Path) -> int:
    if shutil.which("pdftotext") is None:
        sys.exit("pdftotext introuvable : installer poppler-utils (brew install poppler, apt install poppler-utils)")
    corpus = racine / "corpus"
    if not corpus.is_dir():
        sys.exit(f"Pas de dossier corpus/ dans {racine.resolve()}")
    chemin_index = corpus / "index.yaml"
    anciens = {d["fichier"]: d for d in lire_index(chemin_index)}
    sortie = racine / ".index"
    sortie.mkdir(exist_ok=True)

    docs = []
    with (sortie / "pages.jsonl").open("w", encoding="utf-8") as fp:
        for f in sorted(corpus.rglob("*.pdf")):
            rel = f.relative_to(corpus).as_posix()
            d = {**DEFAUTS, **{k: v for k, v in anciens.get(rel, {}).items() if k in CHAMPS_MANUELS}}
            d["fichier"] = rel
            try:
                pages = pages_pdf(f)
            except RuntimeError as e:
                print(f"ÉCHEC  {rel} : {e}", file=sys.stderr)
                continue
            nb_vides = sum(1 for p in pages if len(p.strip()) < 20)
            d["pages"] = len(pages)
            d["texte"] = "absent (PDF scanné ? passer un OCR)" if pages and nb_vides / len(pages) > 0.8 else "ok"
            d["empreinte"] = empreinte(f)
            for i, texte in enumerate(pages, 1):
                fp.write(json.dumps({"fichier": rel, "page": i, "texte": texte}, ensure_ascii=False) + "\n")
            docs.append(d)
            etat = "" if d["texte"] == "ok" else f"  [{d['texte']}]"
            print(f"OK     {rel} : {len(pages)} pages{etat}")
    disparus = set(anciens) - {d["fichier"] for d in docs}
    for rel in sorted(disparus):
        print(f"RETIRÉ {rel} (n'est plus dans corpus/)")
    ecrire_index(chemin_index, docs)
    a_completer = [d["fichier"] for d in docs if not d["titre"] or not d["blocs"]]
    print(f"\n{len(docs)} document(s) indexé(s) dans corpus/index.yaml")
    if a_completer:
        print(f"Métadonnées à compléter (titre, blocs) : {', '.join(a_completer)}")
    return 0


# ---------- recherche ----------

def normaliser(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def charger_pages(racine: Path) -> list[dict]:
    f = racine / ".index" / "pages.jsonl"
    if not f.exists():
        sys.exit("Index absent : lancer d'abord « corpus.py indexer »")
    with f.open(encoding="utf-8") as fp:
        return [json.loads(l) for l in fp]


def extrait(texte: str, termes: list[str], largeur: int = 220) -> str:
    plat = re.sub(r"\s+", " ", texte)
    norm = normaliser(plat)
    pos = min((norm.find(t) for t in termes if norm.find(t) >= 0), default=0)
    debut = max(0, pos - largeur // 3)
    return ("…" if debut else "") + plat[debut:debut + largeur].strip() + "…"


def chercher(racine: Path, requete: str, motif_doc: str | None, bloc: str | None, n: int) -> int:
    pages = charger_pages(racine)
    meta = {d["fichier"]: d for d in lire_index(racine / "corpus" / "index.yaml")}
    expressions = [normaliser(e) for e in re.findall(r'"([^"]+)"', requete)]
    mots = [normaliser(m) for m in re.sub(r'"[^"]*"', " ", requete).split() if len(m) > 1]
    termes = expressions + mots
    if not termes:
        sys.exit("Requête vide")

    resultats = []
    for p in pages:
        if motif_doc and normaliser(motif_doc) not in normaliser(p["fichier"]):
            continue
        if bloc and bloc not in (meta.get(p["fichier"], {}).get("blocs") or []):
            continue
        texte = normaliser(re.sub(r"\s+", " ", p["texte"]))
        if any(e not in texte for e in expressions):
            continue
        comptes = [texte.count(m) for m in mots]
        if mots and not all(comptes):
            continue
        score = sum(10 * texte.count(e) for e in expressions) + sum(comptes)
        resultats.append((score, p))

    resultats.sort(key=lambda r: (-r[0], r[1]["fichier"], r[1]["page"]))
    if not resultats:
        print("Aucun résultat. Essayer moins de mots, ou sans accents ni pluriels.")
        return 1
    print(f"{len(resultats)} page(s) trouvée(s), {min(n, len(resultats))} affichée(s)\n")
    for score, p in resultats[:n]:
        d = meta.get(p["fichier"], {})
        titre = f" — {d['titre']}" if d.get("titre") else ""
        corrige = "  [contient des corrigés]" if d.get("corrige") is True else ""
        print(f"## {p['fichier']}{titre}, page {p['page']} (score {score}){corrige}")
        print(extrait(p["texte"], termes) + "\n")
    return 0


def afficher_page(racine: Path, fichier: str, numero: int) -> int:
    for p in charger_pages(racine):
        if p["fichier"] == fichier and p["page"] == numero:
            print(f"# {fichier}, page {numero}\n")
            print(p["texte"])
            return 0
    print(f"Page introuvable : {fichier}, page {numero}")
    return 1


def lister(racine: Path) -> int:
    docs = lire_index(racine / "corpus" / "index.yaml")
    if not docs:
        print("Index vide : lancer « corpus.py indexer »")
        return 1
    for d in docs:
        blocs = ", ".join(d.get("blocs") or []) or "?"
        print(f"- {d['fichier']} · {d.get('titre') or 'sans titre'} · {d.get('type') or '?'} · "
              f"blocs {blocs} · {d.get('pages', '?')} p. · corrigés : {'oui' if d.get('corrige') else 'non'}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sous = p.add_subparsers(dest="commande", required=True)
    for nom in ["indexer", "chercher", "page", "liste"]:
        s = sous.add_parser(nom)
        s.add_argument("--chantier", default=".")
        if nom == "chercher":
            s.add_argument("requete", nargs="+")
            s.add_argument("--doc", default=None, help="filtre sur le nom du fichier")
            s.add_argument("--bloc", default=None, help="filtre sur un bloc (B0 à B9)")
            s.add_argument("-n", type=int, default=10)
        if nom == "page":
            s.add_argument("fichier")
            s.add_argument("numero", type=int)
    a = p.parse_args()
    racine = Path(a.chantier)
    if a.commande == "indexer":
        return indexer(racine)
    if a.commande == "chercher":
        return chercher(racine, " ".join(a.requete), a.doc, a.bloc, a.n)
    if a.commande == "page":
        return afficher_page(racine, a.fichier, a.numero)
    return lister(racine)


if __name__ == "__main__":
    sys.exit(main())
