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
hop=svg(700,190,'<path class="sk" d="M0 34Q350 -6 700 34V58Q350 18 700 58Q350 18 0 58Z"/><path class="gr" d="M0 176Q350 146 700 176V190H0Z"/><path class="wv" d="M60 168L210 36L350 158L490 36L640 168"/><path class="wd" d="M60 168L150 160"/>'+tx(350,17,'ionosfäär','st')+tx(60,186,'saatja','gt')+tx(640,186,'kaugjaam','gt')+tx(228,132,'vaikuse tsoon')+tx(156,164,'pinnalaine','','start',12),'Laine põrkub ionosfääri ja maa vahel')
dip=svg(700,150,'<path class="wv" d="M150 40H344M356 40H550"/><path class="ln" d="M346 40V118M354 40V118M150 62H550M150 56v12M550 56v12"/><circle cx="150" cy="40" r="4" class="s"/><circle cx="550" cy="40" r="4" class="s"/>'+tx(350,25,'dipool')+tx(338,82,'umbes 143 / sagedus (MHz) meetrit','','end')+tx(366,115,'50 Ω kaabel jaama','','start'),'Dipoolantenn')

def cell(x,t,b):return f'<g transform="translate({x} 0)">{b}{tx(110,142,t)}</g>'
gnd='<path class="th" d="M10 122H210"/>'
antennituubid=svg(700,310,
 '<g>'+cell(5,'dipool','<path class="wv" d="M20 30H106M114 30H200"/><path class="ln" d="M110 32V122M20 30V122M200 30V122"/>'+gnd)
 +cell(240,'ümberpööratud V','<path class="ln" d="M110 22V122"/><path class="wv" d="M107 24L25 96M113 24L195 96"/>'+gnd)
 +cell(475,'maandustasandiga vertikaal','<path class="wv" d="M110 60V12"/><path class="ln" d="M110 64V122"/><path class="wd" d="M110 64L70 98M110 64L150 98M110 64L92 104M110 64L128 104"/>'+gnd)+'</g><g transform="translate(0 158)">'
 +cell(5,'Yagi, suunaga paremale','<path class="ln" d="M40 65H185M110 65V122"/><path class="wv" d="M45 20V110M92 26V104M140 31V99M182 34V96"/>'+gnd)
 +cell(240,'täislaineraam','<path class="wv" d="M65 20H155V98H65Z"/><path class="ln" d="M110 98V122"/>'+gnd)
 +cell(475,'otsast toidetud traat','<path class="wv" d="M28 92L195 24"/><path class="ln" d="M20 88h16v14h-16zM28 102V122M195 24V122"/>'+gnd)+'</g>','Kuus antennitüüpi')
antenni_korgus=svg(700,150,'<path class="gr" d="M0 128H700V150H0Z"/><path class="ln" d="M175 128V104M525 128V44"/><path class="wv" d="M130 104H220M480 44H570"/><path class="wd" d="M175 100V22M168 100L120 26M182 100L230 26"/><path class="wd" d="M532 40L655 8M518 40L395 8"/>'+tx(175,145,'madal: laine läheb üles, side lähedale','gt')+tx(525,145,'kõrge: laine läheb kaugele','gt'),'Antenni kõrgus ja kiirgusnurk')
CSS='.fig{display:block;width:100%;max-width:700px;height:auto;margin:6px 0}.fig text{fill:var(--ink)}.fig .b{fill:var(--blue)}.fig .s{fill:var(--sun)}.fig .bt{fill:#fff}.fig .st,.fig .gt{fill:#11131a}.fig .ln{fill:none;stroke:var(--ink);stroke-width:2}.fig .th{fill:none;stroke:var(--line);stroke-width:1.5}.fig .wv{fill:none;stroke:var(--link);stroke-width:3;stroke-linejoin:round}.fig .wd{fill:none;stroke:var(--link);stroke-width:3;stroke-dasharray:5 5}.fig .sk{fill:#ffd21f}.fig .gr{fill:#8fce9b}'
JOONISED={"vooluahel":circ,"siinus":sine,"tingmargid":sym,"toiteplokk":psu,"saatja":txb,"vastuvotja":rxb,"modulatsioon":modw(),"levi":hop,"dipool":dip,"antennituubid":antennituubid,"antenni-korgus":antenni_korgus}
