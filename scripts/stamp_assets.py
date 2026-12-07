#!/usr/bin/env python3
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGLAGES = Path(__file__).resolve().with_suffix(".json")


def main():
    if not REGLAGES.exists():
        sys.exit(f"Réglages introuvables : {REGLAGES.relative_to(ROOT)}")
    reglages = json.loads(REGLAGES.read_text(encoding="utf-8"))
    page = ROOT / reglages["page"]
    html = page.read_text(encoding="utf-8")
    for nom in reglages["fichiers"]:
        empreinte = hashlib.sha256((ROOT / nom).read_bytes()).hexdigest()[:10]
        motif = rf'((?:href|src)="){re.escape(nom)}(?:\?v=[^"]*)?(")'
        html, n = re.subn(motif, rf"\g<1>{nom}?v={empreinte}\g<2>", html)
        if n != 1:
            sys.exit(f"{nom} : une seule référence attendue dans {reglages['page']}, {n} trouvée(s)")
        print(f"{nom}?v={empreinte}")
    page.write_text(html, encoding="utf-8")
    if reglages.get("dater_donnees"):
        dater_donnees()


def dater_donnees():
    try:
        sortie = subprocess.run(["git", "status", "--porcelain", "--", "data/"], cwd=ROOT,
                                capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        print("data/meta.json : git indisponible, date des données inchangée")
        return
    changements = [l[3:] for l in sortie.splitlines() if l[3:].strip() != "data/meta.json"]
    if changements:
        subprocess.run([sys.executable, str(ROOT / "scripts" / "date_donnees.py")], check=True)


if __name__ == "__main__":
    main()
