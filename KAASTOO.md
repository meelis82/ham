# Kuidas aidata

## Paranda brauseris, viis sammu

1. Ava vajalik fail, näiteks `sisu/kusimused/07-raadiolevi.yaml`. Lehel on iga teema all ka otselink.
2. Vajuta paremal üleval pliiatsit. GitHub teeb sulle ise koopia.
3. Muuda teksti.
4. Vajuta **Commit changes** ja siis **Propose changes**.
5. Vajuta **Create pull request** ning kirjuta, mida ja miks muutsid.

Automaatne kontroll käivitub ise. Kui see on punane, ava rida „Kontrolli sisu“: seal on eesti keeles kirjas, mis on valesti. Valmis lehte ja PDF-i saab vaadata sama kontrolli lõpust, fail `eksam`.

## Küsimuse fail

```yaml
- id: M7D-2
  kusimus: 'Ionosfääri seisundit ja raadiolainete levi mõjutab kõige rohkem:'
  A: Päike.
  B: Kuu.
  C: Veenus.
  oige: A
  selgitus: Päikese kiirgus tekitab ionosfääri ja muudab seda.
```

- Muuda rida `selgitus`. Vajadusel lisa `vananenud:` (nimi või arv on vana) või `tapsustus:` (vastus vajab selgitust), aga mitte mõlemat.
- **Ära muuda** küsimust, vastuseid ega rida `oige`. Need on ametlikud ja kontroll peatab muudatuse. Kui seal on viga, tee Issue koos allikaga.
- Hoia taanded samad. Kui tekstis on koolon, pane kogu tekst ülakomade vahele: `'Näide: nii.'`

## Kirjutamise reeglid

- Kirjuta nii, et sellest saab aru inimene, kes raadiost midagi ei tea.
- Lühikesed laused. Uus sõna kohe lahti seletada või lisada sõnastikku.
- Oma sõnadega. Raamatute ja veebilehtede teksti ega pilte ei kopeerita.
- Sageduste, võimsuste, lubade ja ohutuse juurde lisa allikas.
- Kui D-eksamil seda ei küsita, ütle see välja (väli `eksamil` failis `sisu/alused.yaml`).
