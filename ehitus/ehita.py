#!/usr/bin/env python3
"""Ehitab lehe ja PDF-id kausta valjund/.

  python ehitus/ehita.py             leht koos PDF-idega
  python ehitus/ehita.py --ilma-pdf  ainult leht (kiire, brauserit pole vaja)
"""
from urllib.parse import quote
import html
import json
import math
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from andmed import *
from joonised import CSS as JOONISTE_CSS, JOONISED

EHITUS = JUUR / "ehitus"
VALJA = JUUR / "valjund"
e = html.escape


# ---------- abifunktsioonid ----------
def tabel(veerud, read, klass="fr"):
    return (f'<table class="{klass}"><thead><tr>' + "".join(f"<th>{x}</th>" for x in veerud) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in read) + "</tbody></table>")


def lokaator(laius, pikkus):
    x, y = pikkus + 180, laius + 90
    return (chr(65 + int(x // 20)) + chr(65 + int(y // 10)) + str(int(x % 20 // 2)) + str(int(y % 10 // 1))
            + chr(65 + int(x % 2 * 12)) + chr(65 + int(y % 1 * 24)))


def moot(v):
    return (f"{v:.1f} m" if v >= 3 else f"{v * 100:.1f} cm" if v < 1 else f"{v:.2f} m").replace(".", ",")


ANTENNISAGEDUSED = [("80 m", 3.67), ("10 m", 28.5), ("6 m", 51.51), ("4 m", 70.45), ("2 m", 145.5), ("70 cm", 433.5), ("23 cm", 1297.5)]


def sagedustabel():
    read = ""
    for r in SAGEDUSED:
        d = r.get("D")
        read += (f'<tr class="{"d" if d else ""}"><td><b>{r["ala"]}</b><span>{r["sagedus"]}</span>'
                 + (f'<small>{r["markus"]}</small>' if r.get("markus") else "")
                 + f'</td><td>{f"✓&nbsp;{d}" if d else "ei"}</td><td>{r["B"]}</td><td>{r["A"]}</td><td>{", ".join(r["liigid"])}</td></tr>')
    return ('<table class="fr"><thead><tr><th>Laineala</th><th>D,&nbsp;W</th><th>B,&nbsp;W</th><th>A,&nbsp;W</th>'
            f"<th>Saateliigid</th></tr></thead><tbody>{read}</tbody></table>")


TABELID = {
    "sagedused": sagedustabel,
    "antenni-moodud": lambda: tabel(["Ala", "MHz", "Dipool kokku", "Üks haru või veerandlaine", "Raamantenn"],
                                    [(a, str(f).replace(".", ","), moot(143 / f), moot(71.5 / f), moot(306 / f)) for a, f in ANTENNISAGEDUSED]),
    "linnad": lambda: tabel(["Linn", "Lokaator"] * 2,
                            [sum(([x["linn"], lokaator(x["laius"], x["pikkus"])] for x in LINNAD[i:i + 2]), []) for i in range(0, len(LINNAD), 2)]),
}


def leht(nimi, veeb):
    """Loeb sisu/lehed/NIMI.html, jätab alles veebi või PDF-i osad ja täidab {{...}} kohad."""
    s = (SISU / "lehed" / f"{nimi}.html").read_text(encoding="utf-8")
    ara, alles = ("pdf", "veeb") if veeb else ("veeb", "pdf")
    s = re.sub(rf"<!--{ara}-->.*?<!--/{ara}-->", "", s, flags=re.S)
    s = re.sub(rf"<!--/?{alles}-->", "", s)

    def asenda(m):
        liik, _, v = m[1].partition(":")
        if liik == "joonis":
            return JOONISED[v]
        if liik == "tabel":
            return TABELID[v]()
        if liik == "aadress":
            return LYHIAADRESS
        raise SystemExit(f"{nimi}.html: tundmatu koht {m[0]}")
    return re.sub(r"\{\{([^}]+)\}\}", asenda, s)


# ---------- alused ----------
ALUSTE_SISSE = ("<p>Siin on raadio põhitõed samm-sammult. Neid peatükke ei pea pähe õppima, aga nendega muutuvad "
                "eksamiküsimused loogiliseks. Arvud on praktikas umbkaudsed.</p>")


def peatykk(i, c, veeb):
    s = f'<article class="ch" id="alus-{i}"><h2>{i}. {e(c["pealkiri"])}</h2>' + "".join(f"<p>{e(p)}</p>" for p in c["tekst"])
    if c.get("joonis"):
        s += JOONISED[c["joonis"]]
    if c.get("valem"):
        s += f'<div class="ex"><b>{e(c["valem"])}</b><p>{e(c["naide"])}</p></div>'
    if c.get("eksamil"):
        s += f'<p class="soft eks"><b>Eksamil:</b> {e(c["eksamil"])}</p>'
    t = c["teemad"]
    if veeb:
        s += '<p class="lk">' + "".join(f'<button data-t="{k}">Küsimused: teema {k}</button>' for k in t)
        if i in (14, 15):
            s += '<a href="#antennid">Põhjalikumalt: Antennid ja kalkulaator</a>'
        s += "</p>"
    else:
        s += '<p class="lk">Küsimused: teema ' + " ja ".join(map(str, t)) + "</p>"
    return s + "</article>"


def alused(veeb):
    osad = "".join(peatykk(i, c, veeb) for i, c in enumerate(ALUSED, 1))
    if not veeb:
        return "<h1>Alused</h1>" + ALUSTE_SISSE + osad
    sisukord = "".join(f'<button data-go="alus-{i}">{i}. {e(c["pealkiri"])}</button>' for i, c in enumerate(ALUSED, 1))
    return "<h2>Alused</h2>" + ALUSTE_SISSE + f'<div class="toc">{sisukord}</div>' + osad


# ---------- koostajad ja allikad ----------
KES = f'Õppematerjali aitas koostada {SEADED["koostaja"]} koostöös Claude\'iga, kasutades järgmisi allikaid:'
LOPP = ("Konspekt, selgitused ja praktiline lisainfo on Claude'i koostatud ning osa sellest eksamil ei küsita. "
        f'Allikad on vaadatud {SEADED["allikad_vaadatud"]}.')


def koostajad(veeb):
    if veeb:
        s = ('<h2 style="font-size:20px;color:var(--ink)">Koostajad ja allikad</h2>' + f'<p style="margin-top:8px">{KES}</p><ul style="margin:8px 0;padding-left:20px">'
             + "".join(f'<li><a href="{x["aadress"]}">{x["nimi"]}</a>: {x["milleks"]}</li>' for x in ALLIKAD) + f"</ul><p>{LOPP}</p>")
        if SEADED["repo"]:
            s += (f'<p style="margin-top:8px"><b>Tahad teksti ise muuta?</b> <a href="https://github.com/{SEADED["repo"]}/blob/{SEADED["haru"]}/KAASTOO.md">Juhend kaastöölisele</a>.</p>')
        return s
    kes, _, nimi = SEADED["koostaja"].partition(" (")
    return ('<div style="break-inside:avoid"><h2>Koostajad ja allikad</h2>' + f"<p>{KES}</p><ul>"
            + "".join(f'<li><b>{x["nimi"]}</b>: {x["milleks"]}<br><span class="u">{x["aadress"]}</span></li>' for x in ALLIKAD)
            + f'</ul><p>{LOPP}</p><p class="trap"><b>Kontakt.</b> Küsimused, ettepanekud ja leitud vead: {MEIL} ({kes}, {nimi.rstrip(")")}). Vea puhul lisa küsimuse number.</p></div>')


def ettepanek():
    """Jaluse kontaktikast: GitHubi vormid, kui repo on seadistatud, muidu ainult e-post."""
    if not SEADED["repo"]:
        return "<h2>Kontakt</h2>", "Kui sul on küsimusi, ettepanekuid või leidsid vea, kirjuta:"
    vorm = f'https://github.com/{SEADED["repo"]}/issues/new?template='
    return ("<h2>Tuli idee, kuidas õpikut täiendada?</h2><p>Pane see GitHubis kirja. Vormi täitmiseks on vaja tasuta GitHubi kontot.</p>"
            f'<p class="nupud"><a data-vorm="ettepanek" href="{vorm}2-ettepanek.yml" target="_blank" rel="noopener">Tee ettepanek</a>'
            f'<a data-vorm="viga" href="{vorm}1-viga.yml" target="_blank" rel="noopener">Teata veast</a></p>',
            "Kontot ei ole või on küsimus? Kirjuta:")


# ---------- andmed skriptile ----------
def js(x):
    return json.dumps(x, ensure_ascii=False).replace("</", "<\\/")


def jsread(x):
    return "[\n" + ",\n".join(js(o) for o in x) + "\n]"


def kysimus(n, k):
    o = dict(id=k["id"], m=n, q=k["kusimus"], a=[k["A"], k["B"], k["C"]], c="ABC".index(k["oige"]), w=k["selgitus"], g=k.get("sildid", []))
    if k.get("vananenud"):
        o["old"] = k["vananenud"]
    if k.get("tapsustus"):
        o["dis"] = k["tapsustus"]
    return o


def lisa(t):
    o = dict(b=[[x["pealkiri"], x["tekst"]] for x in t["lisa"]])
    if t.get("tabel"):
        o["t"] = [t["tabel"]["veerud"], t["tabel"]["read"]]
    if t.get("seletustabelid"):
        o["x"] = [[x["pealkiri"], x["veerud"], x["read"], x["tekst"]] for x in t["seletustabelid"]]
    if t.get("harjutused"):
        o["d"] = [[x["pealkiri"], x["sissejuhatus"], x["dialoog"], x["lopp"]] + ([x["pdf"]] if x.get("pdf") else []) for x in t["harjutused"]]
    return o


Q = [kysimus(n, k) for n, k in KUSIMUSED]
MORE = [lisa(t) for t in TEEMAD]


def fondid():
    alad = {"latin": "U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122", "latin-ext": "U+0100-0130,U+0132-0151,U+0154-024F,U+1E00-1EFF"}
    return "".join(f"@font-face{{font-family:Archivo;font-weight:{w};font-display:swap;src:url(fonts/archivo-{s}-{w}-normal.woff2) format('woff2');unicode-range:{u}}}\n"
                   for w in (400, 600, 800) for s, u in alad.items())


def ehita_leht(lehti, artifact=False):
    skript = (EHITUS / "leht.js").read_text(encoding="utf-8")
    parandus = [f'https://github.com/{SEADED["repo"]}/edit/{SEADED["haru"]}/sisu/%s/{f.name}' for f in TEEMAFAILID] if SEADED["repo"] else []
    asendused = {
        "/*SKRIPT*/\n": skript, "/*ALUSTA*/": leht("alusta", True), "/*ACSS*/": JOONISTE_CSS, "/*ALUSED*/": alused(True),
        "/*ANT*/": "<h2>Antennid</h2>" + leht("antennid", True), "/*FREQ*/": "<h2>Lisa: kus tohib rääkida</h2>" + leht("sagedused", True),
        "/*QTH*/": "<h2>QTH ja lokaator</h2>" + leht("qth", True), "/*SRC*/": koostajad(True),
        "/*TOP*/": jsread([[t["pealkiri"], t["kokkuvote"], t["pane_tahele"]] for t in TEEMAD]), "/*MORE*/": jsread(MORE), "/*QS*/": jsread(Q),
        "/*PLAN*/": js([[x["samm"], x["teemad"]] for x in OPPEPLAAN]), "/*DICT*/": js(SONASTIK),
        "/*PARANDA*/": js(parandus), "/*MEIL*/": js(SEADED["kontakt"]), "/*LK*/": str(lehti.get("D-klassi-opik.pdf", "?")), "/*LEHED*/": js(lehti), "/*LYHIAADRESS*/": LYHIAADRESS,
        "/*ETTEPANEK*/": ettepanek()[0], "/*KIRJUTA*/": ettepanek()[1],
        "/*IKOON*/": "data:image/svg+xml," + quote((EHITUS / "ikoon.svg").read_text(encoding="utf-8").strip()),
        "/*KOOSTAJA*/": SEADED["koostaja"].replace(" (", ", ").rstrip(")"),
        "/*PDFKAUST*/": AADRESS if artifact else "",
    }
    h = (EHITUS / "mall.html").read_text(encoding="utf-8")
    for k, v in asendused.items():
        h = h.replace(k, v)
    if not artifact:
        h, n = re.subn(r'<link href="https://fonts\.googleapis[^>]*>\n<style>\n', lambda m: "<style>\n" + fondid(), h)
        assert n == 1, "mallis ei ole fondi linki"
        h = re.sub(r'<meta name="claude:search"[^>]*>', '<meta name="description" content="Raadioamatööri D-klassi eksami konspekt, 150 küsimust, harjutamine ja proovieksam.">', h)
    jaak = re.findall(r"/\*[A-ZÕÄÖÜ]{2,}\*/", h)
    assert not jaak, f"täitmata kohad: {jaak}"
    return h


# ---------- PDF ----------
def sisukord(lk):
    """PDF-i teine leht. lk: ankru nimi -> leheküljenumber."""
    def rida(ankur, nimi, lisa="", nr=""):
        return (f'<li><a href="#{ankur}"><b class="nr">{nr}</b><span>{e(nimi)}</span><small>{e(lisa)}</small><i></i><b>{lk.get(ankur, 0) or "00"}</b></a></li>')

    def osa(pealkiri, read):
        return f'<h2>{e(pealkiri)}</h2><ul class="sk">' + "".join(read) + "</ul>"
    arv = [sum(q["m"] == n for q in Q) for n in range(1, len(TEEMAD) + 1)]
    return (osa("Alustuseks", [rida("plaan", "Õppeplaan", "mis järjekorras õppida"), rida("sonastik", "Sõnastik", f"{len(SONASTIK)} sõna"), rida("kuula", "Kuula kohe, ilma jaama ja loata", "vastuvõtjad internetis"),
                               rida("alused", "Alused", f"{len(ALUSED)} lühikest peatükki")])
            + osa("Eksami teemad", [rida(f"teema-{n}", t["pealkiri"], f"{arv[n - 1]} küsimust", n) for n, t in enumerate(TEEMAD, 1)])
            + osa("Lisad huvilisele", [rida("lisa-antennid", "Antennid", "valik, mõõdud ja ehitamine"), rida("lisa-sagedused", "Kus tohib rääkida", "sagedused"),
                                               rida("lisa-qth", "QTH ja lokaator", "asukoht eetris")])
            + osa("Kontrolli ennast", [rida("vastused", "Vastused", "kiire tabel"), rida("selgitused", "Vastuste selgitused", "miks just see vastus")]))


def oppeplaan(lk):
    """PDF-i kolmas leht: õppimise järjekord koos kastidega, kuhu linnuke teha."""
    o = ""
    for n, x in enumerate(OPPEPLAAN, 1):
        o += f'<div class="samm"><b class="sn">{n}</b><div><h3>{e(x["samm"])}</h3>' + "".join(
            f'<p><a href="#teema-{t}"><i class="kast"></i>Teema {t}. {e(TEEMAD[t - 1]["pealkiri"])}<span>lk {lk.get(f"teema-{t}", 0) or "00"}</span></a></p>' for t in x["teemad"]) + "</div></div>"
    n = len(OPPEPLAAN) + 1
    o += (f'<div class="samm"><b class="sn">{n}</b><div><h3>Proovieksam</h3><p><i class="kast"></i>Vali igast teemast mõni küsimus, kokku 20<span></span></p>'
          f'<p><a href="#vastused"><i class="kast"></i>Kontrolli vastuseid, 15 õiget on läbitud<span>lk {lk.get("vastused", 0) or "00"}</span></a></p></div></div>')
    return ('<p>Teemade numbrid on eksami järjekorras, aga algajal on lihtsam õppida nii. Loe teema läbi, vasta selle küsimustele ja tee kasti linnuke, kui saad enamiku õigeks.</p>'
            f'<p>Kui sa raadiost midagi ei tea, loe enne läbi raamatu esimene leht. Kui mõni sõna on võõras, vaata sõnastikku (lk {lk.get("sonastik", 0) or "00"}). Kui mõni asi jääb segaseks, otsi selle kohta peatükk osast „Alused“ (lk {lk.get("alused", 0) or "00"}).</p>' + o)


def tryki_html(lk):
    algus, n = re.subn(r"<div><h2>Õppeplaan</h2>.*?</ol></div>", "", leht("alusta", False), flags=re.S)
    assert n == 1, "failis alusta.html ei leitud õppeplaani"
    assert algus.count("<div><h2>Sõnastik</h2>") == 1, "failis alusta.html ei leitud sõnastikku"
    algus = algus.replace('<dl class="pairs" id="dict"></dl>', '<dl class="pairs">' + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in SONASTIK) + "</dl>")
    algus = re.sub(r"<style>.*?</style>", "", algus, flags=re.S)
    algus = re.sub(r'<a href="#[^"]*">(.*?)</a>', r"„\1“", algus)
    algus = re.sub(r'<a href="([^"]+)">(.*?)</a>', r'<b>\2</b> <span class="u">\1</span>', algus)

    # Avalehele jääb tutvustus, sõnastik ja kuulamine lähevad pärast õppeplaani.
    avaleht, edasi = algus.split("<div><h2>Sõnastik</h2>")
    edasi = '<div id="sonastik"><h1>Sõnastik</h1>' + edasi

    def lihttabel(v, read):
        return "<table><tr>" + "".join(f"<th>{e(c)}</th>" for c in v) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(str(c))}</td>" for c in r) + "</tr>" for r in read) + "</table>"
    o = ""
    for i, (t, M) in enumerate(zip(TEEMAD, MORE), 1):
        o += (f'<section class="t" id="teema-{i}"><h1>{i}. {e(t["pealkiri"])}</h1><ul>' + "".join(f"<li>{e(x)}</li>" for x in t["kokkuvote"])
              + f'</ul><p class="trap"><b>Pane tähele.</b> {e(t["pane_tahele"])}</p>' + "".join(f'<div class="k"><h3>{e(a)}</h3><p>{e(c)}</p></div>' for a, c in M["b"]))
        if M.get("t"):
            o += lihttabel(*M["t"])
        for h, v, r, x in M.get("x", []):
            o += f'<div class="k"><h3>{e(h)}</h3><p>{e(x)}</p>{lihttabel(v, r)}</div>'
        for h, x, L, y, *_ in M.get("d", []):
            o += f'<div class="k"><h3>{e(h)}</h3><p>{e(x)}</p>' + "".join(f'<p class="tk{" r" if k % 2 else ""}">{e(r)}</p>' for k, r in enumerate(L)) + f"<p>{e(y)}</p></div>"
        o += '<h2>Küsimused</h2><div class="qs">'
        for q in (q for q in Q if q["m"] == i):
            o += f'<div class="q"><p><small>{q["id"]}</small> <b>{e(q["q"])}</b></p>' + "".join(f'<p class="a"><i></i>{"ABC"[k]}. {e(a)}</p>' for k, a in enumerate(q["a"])) + "</div>"
        o += "</div></section>"
    voti = seletused = ""
    for i, t in enumerate(TEEMAD, 1):
        qs = [q for q in Q if q["m"] == i]
        voti += f'<p class="key"><b>{i}. {e(t["pealkiri"])}</b><br>' + " ".join(f'<span>{q["id"].split("-")[1]} <b>{"ABC"[q["c"]]}</b></span>' for q in qs) + "</p>"
        seletused += f'<h2>{i}. {e(t["pealkiri"])}</h2>'
        for q in qs:
            m = f' <em>{"Vananenud" if q.get("old") else "Täpsustus"}: {e(q.get("old") or q["dis"])}</em>' if q.get("old") or q.get("dis") else ""
            seletused += f'<div class="an"><p><small>{q["id"]}</small> <b>{"ABC"[q["c"]]}. {e(q["a"][q["c"]])}</b> {e(q["w"])}{m}</p></div>'
    css = (EHITUS / "trykk.css").read_text(encoding="utf-8").replace("/*JOONISED*/", JOONISTE_CSS)
    return f'''<!DOCTYPE html><html lang="et"><head><meta charset="utf-8"><title>Raadioamatööri D-klassi õpik</title><style>{fondid()}{css}</style></head><body>
<h1 style="font-size:28pt">Raadioamatööri D-klassi õpik</h1><p>150 küsimust 12 teemas koos konspektiga. Eksamil on 20 küsimust, läbimiseks on vaja 15 õiget, aega on kuni kaks tundi. Lisaks tuleb pidada üks FM-raadioside.</p>
{avaleht}
<section class="new"><h1>Sisukord</h1><p><b>Kuidas kasutada:</b> loe teema läbi, märgi küsimustes oma vastus ruutu ja kontrolli raamatu lõpust.</p>{sisukord(lk)}</section>
<section class="new" id="plaan"><h1>Õppeplaan</h1>{oppeplaan(lk)}</section><section class="new">{edasi}</section>
<section class="new" id="alused">{alused(False)}</section>{o}<section class="new an1" id="lisa-antennid"><h1>Lisa: antennid</h1>{leht("antennid", False)}</section><section class="new" id="lisa-sagedused"><h1>Lisa: kus tohib rääkida</h1>{leht("sagedused", False)}</section><section class="new q1" id="lisa-qth"><h1>Lisa: QTH ja lokaator</h1>{leht("qth", False)}</section>
<section class="new" id="vastused"><h1>Vastused</h1><p>Number on küsimuse number teema sees, täht on õige vastus.</p>{voti}</section>
<section class="new" id="selgitused"><h1>Vastuste selgitused</h1>{seletused}
{koostajad(False)}</section></body></html>'''


def tee_pdfid():
    import os
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader
    harjutus = (SISU / "lehed/pmr-harjutus.html").read_text(encoding="utf-8").replace("{{fondid}}", fondid()).replace("{{aadress}}", LYHIAADRESS)
    lehti = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME") or None, args=["--no-sandbox"])

        def tryki(nimi, sisu, jalus):
            f = VALJA / f"{nimi}.tmp.html"
            f.write_text(sisu, encoding="utf-8")
            g = b.new_page()
            g.goto(f.as_uri())
            g.evaluate("document.fonts.ready")
            g.wait_for_timeout(300)
            k = dict(display_header_footer=True, header_template="<span></span>", footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>', outline=True) if jalus else {}
            g.pdf(path=str(VALJA / f"{nimi}.pdf"), prefer_css_page_size=True, print_background=True, tagged=True, **k)
            g.close()
            f.unlink()
            r = PdfReader(VALJA / f"{nimi}.pdf")
            lehti[f"{nimi}.pdf"] = len(r.pages)
            return {a.lstrip("/"): r.get_destination_page_number(d) + 1 for a, d in r.named_destinations.items()}
        # Sisukorra numbrid selguvad alles valmis PDF-ist, seepärast trükitakse õpik kaks korda.
        lk = tryki("D-klassi-opik", tryki_html({}), True)
        uus = tryki("D-klassi-opik", tryki_html(lk), True)
        assert lk and uus == lk, "sisukorra leheküljenumbrid ei klapi"
        ankrud = set(re.findall(r'href="#([^"]+)"', sisukord({}) + oppeplaan({})))
        assert ankrud <= set(lk), f"sisukorras puudub lehekülg: {ankrud - set(lk)}"
        tryki("PMR-harjutus", harjutus, False)
        assert lehti["PMR-harjutus.pdf"] == 1, "Harjutusleht peab mahtuma ühele lehele"
        b.close()
    for nimi, n in lehti.items():
        print(f"{nimi}: {n} lk")
    return lehti


if __name__ == "__main__":
    shutil.rmtree(VALJA, ignore_errors=True)
    VALJA.mkdir()
    shutil.copytree(EHITUS / "fondid", VALJA / "fonts")
    lehti = {} if "--ilma-pdf" in sys.argv else tee_pdfid()
    (VALJA / "index.html").write_text(ehita_leht(lehti), encoding="utf-8")
    if "--artifact" in sys.argv:
        (VALJA / "artifact.html").write_text(ehita_leht(lehti, artifact=True), encoding="utf-8")
    print("Valmis:", VALJA / "index.html")
