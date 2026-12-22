"""Loeb sisu/ kaustast kõik failid ja annab need ehitusskriptidele."""
import re
from pathlib import Path
import yaml

JUUR = Path(__file__).resolve().parent.parent
SISU = JUUR / "sisu"


def loe(nimi):
    return yaml.safe_load((SISU / nimi).read_text(encoding="utf-8"))


SEADED = yaml.safe_load((JUUR / "seaded.yaml").read_text(encoding="utf-8"))
TEEMAFAILID = sorted((SISU / "teemad").glob("*.yaml"))
TEEMAD = [yaml.safe_load(f.read_text(encoding="utf-8")) for f in TEEMAFAILID]
KUSIMUSED = [(n, k) for n, f in enumerate(TEEMAFAILID, 1) for k in loe(f"kusimused/{f.name}")]
ALUSED = loe("alused.yaml")
OPPEPLAAN = loe("oppeplaan.yaml")
TAHED = "abcdefghijklmnopqrsšzžtuvwõäöüxy"
SONASTIK = sorted((next(iter(x.items())) for x in loe("sonastik.yaml")), key=lambda x: [TAHED.find(c) for c in x[0].lower()])
ALLIKAD = loe("allikad.yaml")
SAGEDUSED = loe("sagedused.yaml")
LINNAD = loe("linnad.yaml")
AADRESS = SEADED["aadress"]
LYHIAADRESS = re.sub(r"^https?://|/$", "", AADRESS)
MEIL = "@".join(SEADED["kontakt"])
