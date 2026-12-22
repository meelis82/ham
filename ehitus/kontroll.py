#!/usr/bin/env python3
"""Kontrollib sisu enne ehitamist. Käivita: python ehitus/kontroll.py

Kui ametlik küsimus või õige vastus tõesti muutus (uus ERAÜ fail), kinnita see:
  python ehitus/kontroll.py --kinnita
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
LUKK = Path(__file__).parent / "ametlik.json"
ARVUD = [30, 10, 10, 11, 10, 10, 10, 10, 10, 9, 10, 20]
VALJAD = {"id", "kusimus", "A", "B", "C", "oige", "selgitus", "vananenud", "tapsustus", "sildid"}
vead = []
viga = vead.append

try:
    from andmed import *
    from joonised import JOONISED
except Exception as x:
    sys.exit(f"VIGA: faili ei saa lugeda. Kontrolli taandeid ja jutumärke.\n{x}")


def tekst(koht, v):
    if not isinstance(v, str) or not v.strip():
        viga(f"{koht}: tekst puudub või ei ole tekst. Kui selles on koolon või number, pane see jutumärkidesse.")
    elif "<" in v:
        viga(f"{koht}: HTML ja märk < ei ole siin lubatud")


rasid, idd = {}, set()
for t in range(1, 13):
    n = sum(1 for m, _ in KUSIMUSED if m == t)
    if n != ARVUD[t - 1]:
        viga(f"Teema {t}: küsimusi on {n}, peab olema {ARVUD[t - 1]}")
for t, k in KUSIMUSED:
    i = k.get("id", f"teema {t}, id puudub")
    if i in idd:
        viga(f"{i}: number kordub")
    idd.add(i)
    if not str(i).startswith(f"M{t}D-"):
        viga(f"{i}: on vales failis (teema {t})")
    for v in ("kusimus", "A", "B", "C", "selgitus"):
        tekst(f"{i}, {v}", k.get(v))
    for v in ("vananenud", "tapsustus"):
        if v in k:
            tekst(f"{i}, {v}", k[v])
    if k.get("oige") not in ("A", "B", "C"):
        viga(f"{i}: oige peab olema A, B või C")
    if set(k) - VALJAD:
        viga(f"{i}: tundmatu väli {', '.join(set(k) - VALJAD)}")
    if "vananenud" in k and "tapsustus" in k:
        viga(f"{i}: kasuta ainult ühte: vananenud või tapsustus")
    rasid[i] = hashlib.sha256(json.dumps([k.get(v) for v in ("kusimus", "A", "B", "C", "oige")], ensure_ascii=False).encode()).hexdigest()[:16]

if "--kinnita" in sys.argv:
    LUKK.write_text(json.dumps(rasid, indent=0) + "\n", encoding="utf-8")
    print("Ametlik sõnastus kinnitatud.")
else:
    vana = json.loads(LUKK.read_text(encoding="utf-8"))
    for i in rasid:
        if i in vana and vana[i] != rasid[i]:
            viga(f"{i}: ametlik küsimus, vastus või õige täht muutus. Kui see on meelega ja allikas on olemas, käivita python ehitus/kontroll.py --kinnita")

if len(TEEMAD) != 12:
    viga(f"Teemafaile on {len(TEEMAD)}, peab olema 12")
for n, t in enumerate(TEEMAD, 1):
    for v in ("pealkiri", "pane_tahele"):
        tekst(f"Teema {n}, {v}", t.get(v))
    for x in t.get("kokkuvote", []):
        tekst(f"Teema {n}, kokkuvote", x)
    for x in t.get("lisa", []):
        tekst(f"Teema {n}, lisa pealkiri", x.get("pealkiri"))
        tekst(f"Teema {n}, lisa „{x.get('pealkiri')}“", x.get("tekst"))
    for x in [t.get("tabel")] + t.get("seletustabelid", []):
        for r in (x or {}).get("read", []):
            if len(r) != len(x["veerud"]):
                viga(f"Teema {n}: tabeli reas {r} on vale arv lahtreid")
for n, c in enumerate(ALUSED, 1):
    for x in c["tekst"]:
        tekst(f"Alused {n}", x)
    if c.get("joonis") and c["joonis"] not in JOONISED:
        viga(f"Alused {n}: joonist „{c['joonis']}“ ei ole. Olemas: {', '.join(JOONISED)}")
    if ("valem" in c) != ("naide" in c):
        viga(f"Alused {n}: valem ja naide käivad koos")
    if any(k not in range(1, 13) for k in c["teemad"]):
        viga(f"Alused {n}: teema number peab olema 1–12")
for a, b in SONASTIK:
    tekst(f"Sõnastik, {a}", b)

if vead:
    print("\n".join("VIGA " + v for v in vead))
    sys.exit(1)
print(f"Korras: {len(KUSIMUSED)} küsimust, {len(TEEMAD)} teemat, {len(ALUSED)} aluste peatükki, {len(SONASTIK)} sõna.")
