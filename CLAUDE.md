# Raadioamatööri D-klassi õpik

Eestikeelne õpik ja harjutuskeskkond: üks staatiline HTML-leht ja kaks PDF-i. Avalik aadress on failis `seaded.yaml`.
Vasta ja kirjuta commit'id eesti keeles.

## Käsud

```bash
pip install -r requirements.txt
playwright install chromium            # või CHROME=/tee/chrome ehituskäsu ette
python ehitus/kontroll.py              # sisu kontroll, kiire
python ehitus/ehita.py                 # leht ja PDF-id kausta valjund/
python ehitus/ehita.py --ilma-pdf      # ainult leht
python ehitus/ehita.py --artifact      # lisaks valjund/artifact.html Claude'i artefakti jaoks
```

Enne iga commit'i peavad `kontroll.py` ja `ehita.py` veata läbi minema. GitHub Actions teeb sama.

## Kus mis on

| Koht | Sisu |
|---|---|
| `sisu/kusimused/*.yaml` | 150 eksamiküsimust, õige vastus ja selgitus |
| `sisu/teemad/*.yaml` | teemade konspektid |
| `sisu/alused.yaml` | aluste peatükid algajale |
| `sisu/lehed/*.html` | Alusta, Antennid, Sagedused, QTH ja PMR-harjutusleht |
| `sisu/*.yaml` | sõnastik, õppeplaan, sagedused, linnad, allikad |
| `ehitus/ehita.py`, `andmed.py` | paneb lehe ja PDF-id kokku |
| `ehitus/mall.html`, `leht.js`, `trykk.css` | lehe mall, skript ja PDF-i kujundus |
| `ehitus/joonised.py` | SVG-joonised, sisus kujul `{{joonis:nimi}}` |
| `ehitus/ametlik.json` | ametlikud küsimused, mille vastu kontrollitakse |
| `seaded.yaml` | aadress, repo, koostaja, kontakt |

- `valjund/` tekib ehitamisel. Seda ei muudeta käsitsi ega lisata reposse.
- `<!--veeb-->…<!--/veeb-->` läheb ainult lehele, `<!--pdf-->…<!--/pdf-->` ainult PDF-i.
- Aadresse, kontakti ja lehekülgede arvu ei kirjutata teksti sisse. Need tulevad failist `seaded.yaml` või ehitusest.
- YAML-is pane jutumärkidesse tekst, milles on koolon ja tühik.

## Sisu reeglid

- **Ametlikku küsimust, vastusevariante ja õiget vastust ei muudeta**, ka siis, kui need on vananenud või kohmakad. Selgita vastuolu väljal `vananenud` või `tapsustus` (ainult üks neist). `kontroll.py --kinnita` lukustab uue ametliku teksti: kasuta seda ainult siis, kui ERAÜ küsimustik ise muutus ja omanik on nõus.
- Vananenud küsimused jäävad alles, sest need võivad eksamil tulla. 220 V ei vaja märkust.
- Lugeja ei tea raadiost midagi. Lühikesed laused, iga uus mõiste selgita esimesel kasutamisel.
- Sideharjutus kriisiraadios on „õppus“, mitte „harjutus“.
- Ära tõlgi termineid inglise keelest otse. Võta sõna ERAÜ A-, B- või D-klassi küsimustikust või Amburi lehelt. Kokku lepitud: vastukaal (mitte radiaal ega maandustasand), surnud tsoon, seisulainetegur, antenni ekvivalent, müralukustus, S-pall, raamantenn, ribalaius, kasutegur, kesksoon ja varjestus.
- Näidetes ja arvutustes kasuta sagedusi, mis tasub meelde jätta: 145,5 MHz, 433,5 MHz ja 29,6 MHz (FM-i kutsesagedused) ning 3,67 MHz (Eesti amatöörid 80 m alal). 10 m antennimõõdud on 28,5 MHz järgi, sest seal käib SSB.
- Mis läheb eksamist kaugemale, selle juurde kirjuta, et eksamil seda ei küsita.
- Ära mõtle välja numbreid, sagedusi ega reegleid. Kasuta allikat ja lisa see faili `sisu/allikad.yaml`. Kui sa ei leia allikat, ütle seda.
- Õigusaktide ja võimsuste puhul kontrolli kehtivat teksti Riigi Teatajast.
- Ohutusteksti (elekter, äike, mast, katus) ei lühendata nii, et hoiatus kaoks.

## Kujundus

- Leht peab töötama 375 px laiusel ekraanil ja ilma veateadeteta konsoolis.
- Kirjatüüp Archivo tuleb kaustast `ehitus/fondid/`. Serveri versioon ei lae midagi võõrastelt aadressidelt enne, kui kasutaja nuppu vajutab.
- Edenemine salvestub ainult kasutaja brauserisse. Jälgimist ega vorme lehele ei lisata.
- PMR-harjutusleht peab mahtuma ühele lehele.
- PDF-i 1. leht on tutvustus („Mis juhtub, kui keegi raadiosse räägib“), 2. leht sisukord ja 3. leht õppeplaan. Tutvustus peab mahtuma ühele lehele. Leheküljenumbrid tulevad ehitusel valmis PDF-ist, neid käsitsi ei kirjutata.

## Avaldamine

- Serverisse läheb kausta `valjund/` sisu (ilma failita `artifact.html`), mitte lähtefailid.
- `.github/workflows/server.yml` on välja lülitatud, kuni muutuja `SERVER_HOST` on seadmata.
- Ära avalda, muuda repo nähtavust ega saada midagi serverisse ilma omaniku loata.
- Võtmeid ja paroole reposse ei panda.

Litsentsid on failis `LITSENTS.md`, kaastöölise juhend failis `KAASTOO.md`.
