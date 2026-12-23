"""Joonised (SVG). Uue joonise lisamiseks kirjuta see siia ja lisa nimi JOONISED loendisse."""
import math,html
e=html.escape
def svg(w,h,b,l):return f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-label="{e(l)}">{b}</svg>'
def tx(x,y,s,c='',a='middle',z=14):return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" class="{c}">{e(s)}</text>'
def blk(B,l,note=None):
    n=len(B);w=700;g=22;bw=(w-g*(n-1)-4)/n;o=''
    for i,(a,b) in enumerate(B):
        x=2+i*(bw+g);k='s' if b.startswith('!') else 'b';b=b.lstrip('!')
        o+=f'<rect x="{x:.0f}" y="8" width="{bw:.0f}" height="58" rx="6" class="{k}"/>'+tx(round(x+bw/2),33,a,k+'t',z=14)+tx(round(x+bw/2),53,b,k+'t',z=12)
        if i<n-1:o+=f'<path d="M{x+bw+3:.0f} 37h{g-6}m-6 -5l6 5l-6 5" class="ln"/>'
    return svg(w,74,o,l)
def wave(x0,x1,y,amp,f,cls='ln'):
    return '<path class="'+cls+'" d="'+''.join(f'{"L" if i else "M"}{x} {y-(amp(x) if callable(amp) else amp)*math.sin(f(x)):.1f}' for i,x in enumerate(range(x0,x1+1,2)))+'"/>'
R='<path class="ln" d="M{0} {1}h12l4 -9l8 18l8 -18l8 18l8 -18l8 18l4 -9h12"/>'
circ=svg(700,170,'<path class="ln" d="M120 60V30H330M402 30H560V140H120V96"/><path class="ln" d="M100 60h40M108 72h24M100 84h40M108 96h24"/>'+R.format(330,30)+tx(80,84,'12 V','', 'end')+tx(366,62,'takistus 6 Ω')+tx(360,128,'vool 2 A ringleb terves ahelas')+'<path class="ln" d="M470 140h-14m6 -5l-6 5l6 5"/>','Vooluahel: 12 V aku, 6 oomi, 2 amprit')
sine=svg(700,170,'<path class="th" d="M20 85H690"/>'+wave(20,680,85,52,lambda x:(x-20)/220*2*math.pi,'wv')+'<path class="ln" d="M75 20H295M75 14v12M295 14v12"/>'+tx(185,13,'üks täisvõnge')+'<path class="ln" d="M515 85V33M509 33h12"/>'+tx(515,22,'amplituud')+tx(350,162,'sagedus = mitu täisvõnget ühes sekundis'),'Siinuslaine')
sym=svg(700,120,R.format(15,40)+'<path class="ln" d="M130 40h28M158 24v32M168 24v32M168 40h28"/><path class="ln" d="M240 40h10a8 8 0 0 1 16 0a8 8 0 0 1 16 0a8 8 0 0 1 16 0a8 8 0 0 1 16 0h10"/><path class="ln" d="M365 40h22M387 26v28l24 -14zM411 26v28M411 40h22"/><path class="ln" d="M475 40h72M489 31h44v18h-44z"/><path class="ln" d="M620 66V22M598 22l22 22l22 -22M598 22h44"/>'+tx(51,95,'takisti')+tx(163,95,'kondensaator')+tx(282,95,'pool')+tx(399,95,'diood')+tx(511,95,'kaitse')+tx(620,95,'antenn'),'Skeemi tingmärgid')
psu=blk([('Trafo','230 V → 15 V'),('Alaldi','üks suund'),('Silumine','kondensaator'),('Stabilisaator','püsiv pinge'),('Väljund','!13,8 V =')],'Toiteploki osad')
txb=blk([('Mikrofon','hääl'),('Modulaator','hääl laine peale'),('Võimendi','kuni 10 W'),('Filter','lisalained maha'),('Antenn','!raadiolaine')],'Saatja osad')
rxb=blk([('Antenn','!kõik signaalid'),('Segusti','145,5 → 10,7'),('Filter','üks jaam'),('Demodulaator','heli välja'),('Kõlar','hääl')],'Vastuvõtja osad')
def modw():
    o=''
    def put(y,n,a,f):
        return tx(8,y+5,n,'','start')+wave(150,690,y,a,f,'wv')
    m=lambda x:math.sin((x-150)/270*2*math.pi)
    o+=put(35,'hääl',18,lambda x:(x-150)/270*2*math.pi)
    o+=put(95,'AM: tugevus muutub',lambda x:14+11*m(x),lambda x:(x-150)*.55)
    ph=lambda x:(x-150)*.55-22*(math.cos((x-150)/270*2*math.pi)-1)*.62
    o+=put(155,'FM: sagedus muutub',22,ph)
    return svg(700,185,o,'AM ja FM võrdlus')
hop=svg(700,190,'<path class="sk" d="M0 34Q350 -6 700 34V58Q350 18 700 58Q350 18 0 58Z"/><path class="gr" d="M0 176Q350 146 700 176V190H0Z"/><path class="wv" d="M60 168L210 36L350 158L490 36L640 168"/><path class="wd" d="M60 168L150 160"/>'+tx(350,17,'ionosfäär','st')+tx(60,186,'saatja','gt')+tx(640,186,'kaugjaam','gt')+tx(228,132,'surnud tsoon')+tx(156,164,'pinnalaine','','start',12),'Laine põrkub ionosfääri ja maa vahel')
dip=svg(700,150,'<path class="wv" d="M150 40H344M356 40H550"/><path class="ln" d="M346 40V118M354 40V118M150 62H550M150 56v12M550 56v12"/><circle cx="150" cy="40" r="4" class="s"/><circle cx="550" cy="40" r="4" class="s"/>'+tx(350,25,'dipool')+tx(338,82,'umbes 143 / sagedus (MHz) meetrit','','end')+tx(366,115,'50 Ω kaabel jaama','','start'),'Dipoolantenn')

def cell(x,t,b):return f'<g transform="translate({x} 0)">{b}{tx(110,142,t)}</g>'
gnd='<path class="th" d="M10 122H210"/>'
antennituubid=svg(700,310,
 '<g>'+cell(5,'dipool','<path class="wv" d="M20 30H106M114 30H200"/><path class="ln" d="M110 32V122M20 30V122M200 30V122"/>'+gnd)
 +cell(240,'ümberpööratud V','<path class="ln" d="M110 22V122"/><path class="wv" d="M107 24L25 96M113 24L195 96"/>'+gnd)
 +cell(475,'vastukaaludega vertikaal','<path class="wv" d="M110 60V12"/><path class="ln" d="M110 64V122"/><path class="wd" d="M110 64L70 98M110 64L150 98M110 64L92 104M110 64L128 104"/>'+gnd)+'</g><g transform="translate(0 158)">'
 +cell(5,'Yagi, suunaga paremale','<path class="ln" d="M40 65H185M110 65V122"/><path class="wv" d="M45 20V110M92 26V104M140 31V99M182 34V96"/>'+gnd)
 +cell(240,'raamantenn','<path class="wv" d="M65 20H155V98H65Z"/><path class="ln" d="M110 98V122"/>'+gnd)
 +cell(475,'otsast toidetud traat','<path class="wv" d="M28 92L195 24"/><path class="ln" d="M20 88h16v14h-16zM28 102V122M195 24V122"/>'+gnd)+'</g>','Kuus antennitüüpi')
antenni_korgus=svg(700,150,'<path class="gr" d="M0 128H700V150H0Z"/><path class="ln" d="M175 128V104M525 128V44"/><path class="wv" d="M130 104H220M480 44H570"/><path class="wd" d="M175 100V22M168 100L120 26M182 100L230 26"/><path class="wd" d="M532 40L655 8M518 40L395 8"/>'+tx(175,145,'madal: laine läheb üles, side lähedale','gt')+tx(525,145,'kõrge: laine läheb kaugele','gt'),'Antenni kõrgus ja kiirgusnurk')
# ---------- antenni töö: vool ja pinge, kiirgusmuster ----------
antenni_vool=svg(700,200,'<path class="wv" d="M110 110H344M356 110H590"/><path class="ln" d="M346 110V182M354 110V182"/>'
 +'<path class="s" d="M110 110'+''.join(f'L{x} {110-62*math.sin((x-110)/480*math.pi):.1f}' for x in range(110,591,8))+'L590 110Z" opacity=".55"/>'
 +'<path class="wd" d="'+''.join(f'{"L" if x>110 else "M"}{x} {110-62*math.cos((x-110)/480*math.pi):.1f}' for x in range(110,591,8))+'"/>'
 +tx(350,38,'vool on suurim keskel')+tx(104,40,'pinge','','start')+tx(596,192,'pinge on suurim otstes','','end')+tx(338,176,'kaabel: palju voolu, vähe pinget','','end'),'Voolu ja pinge jaotus poollainedipoolil')
# Horisontaalse dipooli muster traadiga risti, 28,5 MHz, keskmine pinnas. Arvutatud NEC-2 mudeliga, samm 3 kraadi seniidist horisondini.
MUSTER=[('1/4 lainet', 63, [0.987, 0.987, 0.988, 0.99, 0.992, 0.994, 0.996, 0.998, 1.0, 1.0, 0.999, 0.996, 0.991, 0.983, 0.972, 0.956, 0.936, 0.911, 0.88, 0.843, 0.8, 0.75, 0.693, 0.628, 0.557, 0.479, 0.394, 0.303, 0.207, 0.105]), ('1/2 lainet', 28, [0.244, 0.243, 0.242, 0.24, 0.24, 0.244, 0.256, 0.276, 0.308, 0.35, 0.403, 0.464, 0.531, 0.603, 0.677, 0.749, 0.819, 0.881, 0.934, 0.973, 0.996, 0.999, 0.98, 0.937, 0.87, 0.777, 0.66, 0.52, 0.361, 0.186]), ('1 laine', 14, [0.23, 0.229, 0.227, 0.229, 0.239, 0.266, 0.312, 0.377, 0.458, 0.548, 0.642, 0.732, 0.809, 0.864, 0.887, 0.869, 0.802, 0.683, 0.514, 0.306, 0.132, 0.28, 0.527, 0.749, 0.913, 0.994, 0.977, 0.856, 0.638, 0.342])]
def muster(x,nimi,nurk,g):
    p=[(math.radians(90-3*i),r) for i,r in enumerate(g)];p=[(math.pi-a,r) for a,r in reversed(p)]+p[1:]
    X=lambda a,r:f'{x+100*r*math.cos(a):.1f} {128-100*r*math.sin(a):.1f}'
    return (f'<path class="th" d="M{x-104} 128A104 104 0 0 1 {x+104} 128"/><path class="wv" fill="none" d="M{x} 128L'+'L'.join(X(a,r) for a,r in p)+'Z"/>'
            +f'<path class="ln" d="M{x-108} 128H{x+108}"/>'+tx(x,150,f'kõrgus {nimi}')+tx(x,170,f'tugevaim {nurk}° all' if nurk<60 else "enamik läheb üles"))
kiirgusmuster=svg(700,180,''.join(muster(118+232*i,*m) for i,m in enumerate(MUSTER)),'Dipooli kiirgus külgvaates kolmel kõrgusel')
# ---------- ehitusjuhendite joonised ----------
def moot(x1,y1,x2,y2,s,dx=0,dy=-8,a='middle'):
    """Mõõtjoon kahe otsakriipsuga ja kiri selle juures."""
    v=x1==x2;o=(f'M{x1} {y1}V{y2}M{x1-6} {y1}h12M{x2-6} {y2}h12' if v else f'M{x1} {y1}H{x2}M{x1} {y1-6}v12M{x2} {y2-6}v12')
    return f'<path class="mt" d="{o}"/>'+tx((x1+x2)/2+dx,(y1+y2)/2+dy,s,'',a,19)
T=lambda x,y,s,a='middle',c='':tx(x,y,s,c,a,19)
ehita_gp=svg(700,420,'<path class="wd" d="M190 200L140 296M190 200L240 296"/><path class="wv" d="M190 190V50M190 200L87 303M190 200L293 303"/><path class="ln" d="M172 190h36v10h-36zM182 200v22h16v-22M190 222V400"/>'
 +moot(150,50,150,190,'50 cm',-12,6,'end')+T(204,80,'kiirgur','start')+T(204,392,'kaabel','start')+T(190,30,'küljelt')
 +T(20,335,'4 vastukaalu,','start')+T(20,360,'igaüks 52 cm','start')+'<path class="mt" d="M190 200H290M250 200A60 60 0 0 1 232 242"/>'+T(262,232,'45°','start')
 +'<path class="wv" d="M510 160L440 90M590 160L660 90M510 240L440 310M590 240L660 310"/><rect x="500" y="150" width="100" height="100" rx="8" class="pl"/><circle cx="550" cy="200" r="27" class="ln"/><circle cx="550" cy="200" r="8" class="b"/><path class="ln" d="M505 155l10 10M595 155l-10 10M505 245l10 -10M595 245l-10 -10"/>'
 +T(550,30,'pesa SO-239 pealt')+T(550,58,'keskel kiirgur')+T(550,350,'nurkade aukudes')+T(550,375,'vastukaalud'),'2 m vertikaali ehitus: kiirgur 50 cm, neli 52 cm vastukaalu 45 kraadi all')
puu=lambda x:f'<circle cx="{x}" cy="62" r="42" class="gr"/><path class="ln" d="M{x} 62V240"/>'
ehita_dipool=svg(700,470,'<path class="gr" d="M0 240H700V256H0Z"/>'+puu(48)+puu(652)
 +'<path class="mt" d="M48 62L128 70M572 70L652 62" stroke-dasharray="6 5"/><path class="wv" d="M142 72Q240 84 334 86M366 86Q460 84 558 72"/><path class="ln" d="M128 64h14v14h-14zM558 64h14v14h-14zM334 76h32v22h-32zM350 98V240"/>'
 +moot(142,46,334,46,'19,5 m')+moot(366,46,558,46,'19,5 m')+T(110,104,'nöör')+T(150,124,'isolaator','start')+T(362,140,'balun ja kaabel','start')+moot(300,98,300,240,'umbes 10 m',-12,6,'end')
 +T(150,292,'traadi ots')+'<rect x="70" y="350" width="110" height="34" rx="10" class="pl"/><circle cx="90" cy="367" r="7" class="ln"/><circle cx="160" cy="367" r="7" class="ln"/><path class="mt" d="M10 367H84" stroke-dasharray="6 5"/><path class="wv" d="M330 367H198Q176 350 160 367Q176 384 198 367"/><path class="ln" d="M200 360v14M208 360v14M216 360v14M224 360v14M232 360v14"/>'
 +T(40,346,'nöör')+T(125,412,'isolaator')+T(222,346,'keera ümber','start')
 +T(540,292,'keskplaat')+'<rect x="460" y="310" width="160" height="100" rx="8" class="pl"/><path class="wv" d="M370 332H480V346H500M690 332H600V346H580"/><circle cx="480" cy="332" r="6" class="ln"/><circle cx="600" cy="332" r="6" class="ln"/><rect x="500" y="336" width="80" height="50" rx="5" class="b"/>'+tx(540,367,'1 : 1','bt','middle',19)+'<path class="ln" d="M534 386V450M546 386V450"/>'+T(558,440,'kaabel','start')+T(448,440,'tõmme on plaadil'),'80 m traatdipooli ehitus')
ehita_yagi=svg(700,470,'<rect x="82" y="222" width="400" height="12" rx="4" class="pl"/><path class="lt" d="M100 70V386M242 90V223M242 233V366M465 94V362"/>'
 +T(100,30,'reflektor')+T(100,54,'105,1 cm')+T(256,30,'aktiivne element')+T(256,54,'2 × 45,1 cm')+T(465,30,'direktor')+T(465,54,'89,2 cm')
 +moot(100,420,242,420,'20,3 cm',0,28)+moot(242,420,465,420,'31,8 cm',0,28)
 +'<path class="ln" d="M310 190h90m-9 -7l9 7l-9 7"/>'+T(355,176,'suund')
 +T(612,110,'ühendus')+'<path class="lt" d="M612 130V208M612 238V316"/><path class="wv" d="M612 198H660Q672 198 672 210V236Q672 248 660 248H612"/><path class="ln" d="M530 190H596M530 256H596M530 190Q520 223 530 256M524 223H500"/>'
 +T(590,180,'kesksoon','end')+T(590,282,'varjestus','end')+T(650,180,'U-traat')+T(612,344,'vahe 2,5 cm'),'Mõõdulindist Yagi pealtvaates ja aktiivse elemendi ühendus')
CSS='.fig{display:block;width:100%;max-width:700px;height:auto;margin:6px 0}.fig text{fill:var(--ink)}.fig .b{fill:var(--blue)}.fig .s{fill:var(--sun)}.fig .bt{fill:#fff}.fig .st,.fig .gt{fill:#11131a}.fig .ln{fill:none;stroke:var(--ink);stroke-width:2}.fig .th{fill:none;stroke:var(--line);stroke-width:1.5}.fig .wv{fill:none;stroke:var(--link);stroke-width:3;stroke-linejoin:round}.fig .wd{fill:none;stroke:var(--link);stroke-width:3;stroke-dasharray:5 5}.fig .sk{fill:#ffd21f}.fig .gr{fill:#8fce9b}.fig .mt{fill:none;stroke:var(--soft,#555b68);stroke-width:1.5}.fig .pl{fill:var(--old,#fff1b8);stroke:var(--ink);stroke-width:2}.fig .lt{fill:none;stroke:var(--sun);stroke-width:11;paint-order:stroke}'
JOONISED={"vooluahel":circ,"siinus":sine,"tingmargid":sym,"toiteplokk":psu,"saatja":txb,"vastuvotja":rxb,"modulatsioon":modw(),"levi":hop,"dipool":dip,"antennituubid":antennituubid,"antenni-korgus":antenni_korgus,
 "antenni-vool":antenni_vool,"kiirgusmuster":kiirgusmuster,"ehita-gp":ehita_gp,"ehita-dipool":ehita_dipool,"ehita-yagi":ehita_yagi}
