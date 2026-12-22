# Raadioamatööri D-klassi õpik

Eestikeelne õppematerjal raadioamatööri D-klassi eksamiks: alused algajale, 150 küsimust selgitustega, harjutamine, proovieksam ja prinditavad PDF-id.

**Leht:** https://temp.sipsu.eu/eksam/

## Tahad midagi parandada?

- **Lihtsaim:** ava [Issues](../../issues/new/choose) ja kirjelda viga või ettepanekut.
- **Paranda ise brauseris:** vaata [KAASTOO.md](KAASTOO.md). Programmeerimist oskama ei pea.
- GitHubi kontot ei ole? Kirjuta e-postiga, aadress on lehe lõpus.

## Kus mis asub

| Mida muuta | Fail |
|---|---|
| Küsimuste selgitused | `sisu/kusimused/` |
| Teemade konspekt | `sisu/teemad/` |
| Alused, 16 peatükki | `sisu/alused.yaml` |
| Sõnastik | `sisu/sonastik.yaml` |
| Algaja sissejuhatus, antennid, QTH | `sisu/lehed/` |
| Sagedused ja võimsused | `sisu/sagedused.yaml` |
| Allikad | `sisu/allikad.yaml` |
| Aadress, repo, kontakt | `seaded.yaml` |
| Joonised, kujundus, PDF | `ehitus/` |

## Ehitamine oma arvutis

```bash
pip install -r requirements.txt
playwright install chromium
python ehitus/kontroll.py   # kontrollib sisu
python ehitus/ehita.py      # tulemus kausta valjund/
```

Ainult leht ilma PDF-ideta: `python ehitus/ehita.py --ilma-pdf`. Kui kasutad juba olemasolevat Chrome'i, anna selle asukoht: `CHROME=/usr/bin/google-chrome`.

Kaust `valjund/` ongi valmis veebileht. Selle sisu läheb serveris kausta `eksam/`.

## Litsents ja allikad

Tekst ja joonised: CC BY-SA 4.0. Kood: MIT. Eksamiküsimused ei kuulu nende litsentside alla. Täpsemalt [LITSENTS.md](LITSENTS.md).
