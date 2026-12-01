#!/usr/bin/env python3
"""Holiday Log: folheto dobrável EIC (A4 paisagem, 3 painéis, preto puro)."""
import sys
from weasyprint import HTML

OUT = sys.argv[1] if len(sys.argv) > 1 else "holiday-log.pdf"

# ---------------------------------------------------------------- icons
ICONS = {
    "compass": '<circle cx="16" cy="16" r="11"/><path d="M20.5 11.5 L18 18 L11.5 20.5 L14 14 Z"/><path d="M16 3.5v2.5M16 26v2.5M3.5 16h2.5M26 16h2.5"/>',
    "magnifier": '<circle cx="13.5" cy="13.5" r="9"/><path d="M20.4 20.4 L28 28" stroke-width="3.2"/><path d="M9.8 18 L13.5 8.5 L17.2 18 M11 15h5"/>',
    "pin": '<path d="M16 29 C10 22 6.5 17.5 6.5 12.5 a9.5 9.5 0 0 1 19 0 C25.5 17.5 22 22 16 29 Z"/><circle cx="16" cy="12.5" r="3.6"/>',
    "headphones": '<path d="M6 19 v-3 a10 10 0 0 1 20 0 v3"/><rect x="4" y="18" width="6" height="9" rx="2.2"/><rect x="22" y="18" width="6" height="9" rx="2.2"/>',
    "bubbles": '<path d="M5 4.5 h15 a2 2 0 0 1 2 2 v8 a2 2 0 0 1 -2 2 h-8 l-5 4 v-4 h-2 a2 2 0 0 1 -2 -2 v-8 a2 2 0 0 1 2 -2 Z"/><path d="M10.6 8.8 a2.2 2.2 0 1 1 3.5 1.7 c-.9.6-1.4 1.1-1.4 2"/><path d="M12.7 14.2 v.2"/><path d="M17 19.5 h8.5 a2 2 0 0 1 2 2 v4 a2 2 0 0 1 -2 2 h-1.5 v3 l-4 -3 h-3 a2 2 0 0 1 -2 -2 v-4 a2 2 0 0 1 2 -2 Z"/>',
    "flag": '<path d="M3 28.5 L12 13 L17 21 L21 16 L29 28.5 Z"/><path d="M12 13 V3.5"/><path d="M12 3.5 l9 3.2 -9 3.2"/>',
    "polaroid": '<rect x="5.5" y="3.5" width="21" height="25" rx="1.6"/><rect x="8.5" y="6.5" width="15" height="14"/><circle cx="13.5" cy="11" r="1.8"/><path d="M8.5 20.5 l5 -5 3.5 3.5 2.5 -2.5 4 4"/>',
    "stamp": '<path d="M13 4.5 h6 a1.5 1.5 0 0 1 1.5 1.5 v3 c0 3.5 4 4.5 4 9 h-17 c0 -4.5 4 -5.5 4 -9 v-3 a1.5 1.5 0 0 1 1.5 -1.5 Z"/><rect x="4.5" y="18" width="23" height="4.5" rx="1"/><path d="M5 28 h22"/>',
    "megaphone": '<path d="M4.5 12.5 h6 l13 -6.5 v20 l-13 -6.5 h-6 Z"/><path d="M9.5 19.5 l1.6 7 h3.4 l-1.4 -6.4"/><path d="M26.5 12 q3 4 0 8"/>',
    "signpost": '<path d="M16 3.5 V29"/><path d="M16 6 h9.5 l3 3 -3 3 h-9.5"/><path d="M16 15 h-9.5 l-3 3 3 3 h9.5"/><path d="M11 29 h10"/>',
}


def icon(name, size="13mm"):
    return f'<img src="icons/{name}.png" style="width:{size};height:{size}">'


def head(n, ic, title, pt, tilt=-5, stamp=True):
    st = '<span class="stb"><span>STAMP</span></span>' if stamp else ''
    return (f'<div class="bh"><span class="n">{n}</span>'
            f'<span class="ic">{icon(ic)}</span>'
            f'<div class="t"><b>{title}</b><i>{pt}</i></div>{st}</div>')


def steps(items):
    out = '<div class="steps">'
    for i, (en, pt) in enumerate(items, 1):
        out += (f'<div class="stp"><span class="sn">{i}</span><div class="sx">{en}'
                f'<span class="pt">{pt}</span></div></div>')
    return out + '</div>'


def tag(txt):
    return f'<span class="tag">{txt}</span>'


def bk(w=20):
    return f'<span class="bk" style="width:{w}mm"></span>'


def perf():
    return '<div class="perf"></div>'


def corners():
    pts = {
        "tl": "0,0 5,0 0,5", "tr": "5,0 0,0 5,5",
        "bl": "0,5 0,0 5,5", "br": "5,5 5,0 0,5",
    }
    out = ""
    for k, p in pts.items():
        out += (f'<svg class="pc {k}" width="5mm" height="5mm" viewBox="-.6 -.6 6.2 6.2" style="overflow:visible">'
                f'<polygon points="{p}" fill="#fff" stroke="#000" stroke-width=".35"/></svg>')
    return out


def tape(cls, rot):
    return (f'<svg class="tp {cls}" style="transform:rotate({rot}deg);overflow:visible" width="16mm" height="6.2mm" viewBox="-1 -1 32 12.4">'
            '<polygon points="0,1 30,0 29,9.4 1,10.4" fill="#fff" stroke="#000" stroke-width=".6"/>'
            '<path d="M5 2.6 L4.4 8.4 M25 2.2 L24.4 7.9" stroke="#000" stroke-width=".5"/></svg>')


def ex(en, pt=None):
    p = f'<div class="exp">{pt}</div>' if pt else ''
    return f'<div class="exr"><span class="lbl">Example</span><div class="ex">{en}{p}</div></div>'


def turn():
    return '<div class="yt"><span class="lbl">Your turn</span></div>'


def turn_in(inner, pt=None):
    p = f'<div class="exp">{pt}</div>' if pt else ''
    return f'<div class="exr"><span class="lbl">Your turn</span><div class="ex2">{inner}{p}</div></div>'


def field(en, pt, grow=True, w=None):
    st = f' style="width:{w}mm"' if w else ''
    return (f'<div class="fl"><span class="fb"><b>{en}</b><i>{pt}</i></span>'
            f'<span class="ln"{st}></span></div>')


def chips(items):
    return '<div class="chips">' + ''.join(
        f'<div class="chip">{en}<i>{pt}</i></div>' for en, pt in items) + '</div>'


def lines(n, h=7.4):
    return ''.join(f'<div class="wl" style="height:{h}mm"></div>' for _ in range(n))


# ---------------------------------------------------------------- blocks
def b1():
    return f'''<div class="blk">{head(1, "compass", "How it works", "Como funciona", -4, False)}
{steps([("Do the missions. Draw, stick and write.", "Faça as missões. Desenhe, cole e escreva."),
        ("Bring it back in the first week of class.", "Traga na primeira semana de aula."),
        ("Your teacher stamps each mission.", "O professor carimba cada missão.")])}
<div class="kt">
<div class="kr"><div class="kc">{tag("KIDS")}</div><div class="kx">Draw and write words.<span class="pt">Desenhe e escreva palavras.</span></div></div>
<div class="kr"><div class="kc">{tag("TEENS")}</div><div class="kx">Draw and write sentences.<span class="pt">Desenhe e escreva frases.</span></div></div>
<div class="kr"><div class="kc">{tag("TEENS +")}</div><div class="kx">One extra line for you.<span class="pt">Uma linha extra para você.</span></div></div>
</div></div>'''


def b2():
    return f'''<div class="blk grow">{head(2, "magnifier", "Found it", "Ache o inglês", 4)}
{steps([("Look for English on a label, a sign, a game or a series.", "Procure inglês em um rótulo, uma placa, um jogo ou uma série."),
        ("Stick it here or copy it.", "Cole aqui ou copie.")])}
<div class="frame" style="height:34mm;margin-top:3.4mm">{tape("l", -5)}{tape("r", 4)}</div>
{ex("“Out of order”, on a vending machine.", "Fora de serviço.")}
{turn()}
<div class="cols"><span style="flex:1.6">Word or phrase <i>Palavra ou frase</i></span><span style="flex:1">Where I saw it <i>Onde eu vi</i></span></div>
<div class="row2"><span class="ln" style="flex:1.6"></span><span class="ln" style="flex:1"></span></div>
<div class="row2"><span class="ln" style="flex:1.6"></span><span class="ln" style="flex:1"></span></div>
<div class="row2"><span class="ln" style="flex:1.6"></span><span class="ln" style="flex:1"></span></div>
</div>'''


def mapbox(kind="", txt=""):
    return f'<div class="mb {kind}">{txt}</div>'


def b3():
    r1 = mapbox() * 3 + mapbox("dash", "Next stop 2027?")
    r2 = mapbox() * 4
    r3 = mapbox() * 3 + mapbox("eic", "EIC")
    return f'''<div class="blk">{head(3, "pin", "My map", "Lugares onde eu estive", 5)}
{steps([("Write or draw the places you went to.", "Escreva ou desenhe os lugares aonde você foi."),
        ("Start at EIC. Connect the places with a pen.", "Comece na EIC. Ligue os lugares com a caneta.")])}
<div class="rl"><b>Another country</b><i>outro país</i></div><div class="mrow">{r1}</div>
<div class="rl"><b>In Brazil</b><i>no Brasil</i></div><div class="mrow">{r2}</div>
<div class="rl"><b>Near home</b><i>perto de casa</i></div><div class="mrow">{r3}</div>
<div class="legend"><span class="lg k"></span>Start: EIC <span class="lg d"></span>Next stop: 2027<i> · Início: EIC · Próxima parada: 2027</i></div>
{ex("I’ve been to the beach.")}
{turn_in("I’ve been to " + bk(22) + " with " + bk(16) + ".", "Eu já fui a ___ com ___.")}
</div>'''


def b4():
    return f'''<div class="blk">{head(4, "headphones", "My pick", "Minha escolha", -5)}
{steps([("Pick one thing in English that you loved.", "Escolha uma coisa em inglês de que você gostou."),
        ("Circle one.", "Circule um.")])}
{chips([("song", "música"), ("series", "série"), ("game", "jogo"), ("video", "vídeo")])}
<div class="pick">
<div class="cv"><div class="frame sq">{corners()}</div><div class="cap">Draw the cover<i>Desenhe a capa</i></div></div>
<div class="pf">
{field("Title", "Título")}
{field("A phrase I heard", "Uma frase que ouvi")}
<div class="exs">Example: “Let’s go!” <i>Vamos lá!</i></div>
</div></div>
<div class="sl">{tag("TEENS +")} I like it because {bk(30)}.</div>
<div class="spt">Eu gosto porque ___.</div>
</div>'''


def b5():
    return f'''<div class="blk">{head(5, "bubbles", "Ask someone", "Pergunte a alguém", 4)}
{steps([("Ask someone in your family.", "Pergunte a alguém da sua família."),
        ("Write the answer in Portuguese. Then say it in English.", "Escreva a resposta em português. Depois diga em inglês.")])}
<div class="q">{tag("KIDS")}<div>What do you like to do on holidays?<span class="pt">O que você gosta de fazer nas férias?</span></div></div>
<div class="q r">{tag("TEENS")}<div>What was the best part of your year?<span class="pt">Qual foi a melhor parte do seu ano?</span></div></div>
{field("I asked", "Eu perguntei para")}
<div class="fb2"><b>The answer</b><i>A resposta</i></div>
{lines(2, 7)}
<div class="fb2"><b>In English</b><i>Em inglês</i></div>
{lines(1, 7)}
</div>'''


def b6():
    return f'''<div class="blk grow">{head(6, "flag", "First time", "Pela primeira vez", -4)}
{steps([("Draw something you did for the first time.", "Desenhe algo que você fez pela primeira vez.")])}
<div class="frame" style="height:26mm">{corners()}</div>
{ex("For the first time, I rode a horse.", "Pela primeira vez, eu andei a cavalo.")}
{turn_in("For the first time, I " + bk(36) + ".", "Pela primeira vez, eu ___.")}
<div class="sl">{tag("TEENS +")} It was {bk(18)} because {bk(18)}.</div>
<div class="spt">Foi ___ porque ___.</div>
</div>'''


def b7():
    return f'''<div class="blk grow">{head(7, "polaroid", "My best moment", "Meu melhor momento", 5)}
{steps([("Draw the best moment of your holidays. Make it big!", "Desenhe o melhor momento das suas férias. Capriche!"),
        ("Tell the class about it. Say it out loud three times.", "Conte para a turma. Diga em voz alta três vezes.")])}
<div class="polar" style="margin-top:3.2mm">{tape("c2", -3)}
<div class="pin"></div>
<div class="pcap"><span>This is when I {bk(34)}.</span><i>É quando eu ___.</i></div></div>
<div class="rep">Out loud <span class="ci"></span><span class="ci"></span><span class="ci"></span><i>em voz alta</i></div>
</div>'''


def stamp_cell(label):
    return f'<div class="sc"><div class="so"><div class="si"></div></div><b>{label}</b></div>'


def b8():
    cells = ''.join(stamp_cell(x) for x in
                    ["Found it", "My map", "My pick", "Ask someone", "First time", "Best moment"])
    return f'''<div class="blk">{head(8, "stamp", "Back in class", "Carimbos do professor", -5)}
{steps([("Your teacher stamps each mission in the first week.", "O professor carimba cada missão na primeira semana.")])}
<div class="sgrid">{cells}</div>
</div>'''


def b9():
    return f'''<div class="blk">{head(9, "megaphone", "My sentence", "Minha frase", 4)}
{steps([("Write one sentence to tell the class about your holidays.", "Escreva uma frase para contar à turma sobre as suas férias."),
        ("Say it out loud three times.", "Diga em voz alta três vezes.")])}
{ex("This summer, I went to the beach and ate açaí.", "Neste verão, eu fui à praia e comi açaí.")}
{turn()}
<div class="sl">This summer, I</div>
{lines(3, 7.6)}
<div class="rep">Out loud <span class="ci"></span><span class="ci"></span><span class="ci"></span><i>em voz alta</i></div>
</div>'''


def goal(tg, opts=None, extra=""):
    c = ''
    if opts:
        c = '<span class="gc">Circle one <i>circule um</i></span>'
    return f'''<div class="goal"><div class="gh">{tag(tg)}{c}</div>
{chips(opts) if opts else ''}
<div class="sl2">In 2027, I want to</div>
{lines(2, 7)}{extra}</div>'''


def b10():
    return f'''<div class="blk grow">{head(8, "signpost", "My goals for 2027", "Minhas metas para 2027", -4, False)}
<p class="lead">Next stop: 2027. Circle an idea, then write your goal.<span class="pt">Próxima parada: 2027. Circule uma ideia e escreva a sua meta.</span></p>
{goal("ENGLISH", [("speak", "falar"), ("listen", "ouvir"), ("read", "ler"), ("write", "escrever")])}
{goal("A PLACE", [("beach", "praia"), ("mountains", "montanha"), ("big city", "cidade grande"), ("another country", "outro país")],
      '<div class="note">Add this place to the dashed box on your map.<i>Coloque este lugar na caixa tracejada do mapa.</i></div>')}
{goal("SOMETHING NEW", [("sport", "esporte"), ("music", "música"), ("food", "comida"), ("game", "jogo")])}
{goal("MY OWN")}
<div class="sign"><div class="sg1"><b>My promise</b><i>Minha promessa</i><span>I’ll do my best.</span></div>
<div class="sg2"><span class="ln"></span><small>Signed <i>Assinatura</i></small></div>
<div class="sg3"><span class="ln"></span><small>Date <i>Data</i></small></div></div>
</div>'''


def cover():
    idx = [("1", "How it works", "Como funciona", "compass"), ("2", "Found it", "Ache o inglês", "magnifier"),
           ("3", "My map", "Lugares onde eu estive", "pin"), ("4", "My pick", "Minha escolha", "headphones"),
           ("5", "Ask someone", "Pergunte a alguém", "bubbles"), ("6", "First time", "Pela primeira vez", "flag"),
           ("7", "My best moment", "Meu melhor momento", "polaroid"), ("8", "My goals for 2027", "Minhas metas para 2027", "signpost")]
    rows = ''.join(
        f'<div class="ir"><span class="n">{n}</span><div class="it"><b>{t}</b><i>{p}</i></div>{icon(ic, "6.6mm")}</div>'
        for n, t, p, ic in idx)
    return f'''<div class="cvr">
<div class="ctop"><img src="logo.png" style="height:17mm"><div class="seal"><div class="s2"><small>SUMMER</small><b>26·27</b><small>EIC</small></div></div></div>
<h1>Holiday<br>Log</h1>
<div class="sub">SUMMER 2026–27 · KIDS &amp; TEENS</div>
<div class="subpt">Diário de férias</div>
<div class="label"><div class="lt">This log belongs to<i>Este diário é de</i></div>
<div class="fl"><span class="fb"><b>Name</b></span><span class="ln"></span></div>
<div class="fl"><span class="fb"><b>Class</b></span><span class="ln"></span></div></div>
<div class="ticket"><div class="tl"><b>Bring it back</b><span>in the first week of class.</span><i>Traga na primeira semana de aula.</i></div>
<div class="tr"><div class="so2"></div><small>Received</small></div></div>
<div class="inside"><b>Inside</b> <i>Neste folheto</i></div>
{rows}
<div class="band"></div></div>'''


# ---------------------------------------------------------------- css
CSS = r'''
@page { size: 297mm 210mm; margin: 0 }
* { box-sizing: border-box }
html, body { margin: 0; padding: 0; color: #000; background: #fff }
body { font-family: 'Source Sans 3', sans-serif; font-size: 8.4pt; line-height: 1.22 }
i { font-style: italic; font-family: 'Lora', serif }
.page { position: relative; width: 297mm; height: 210mm; overflow: hidden; page-break-after: always }
.page:last-child { page-break-after: auto }
.panel { position: absolute; top: 0; width: 99mm; height: 210mm; padding: 8mm 6mm 7mm 6mm; display: flex; flex-direction: column }
.panel.p1 { left: 0; padding-left: 8mm } .panel.p2 { left: 99mm } .panel.p3 { left: 198mm; padding-right: 8mm }
.panel.cvp { padding-right: 11mm }
.fold { position: absolute; width: 0; border-left: .6pt solid #000; height: 3mm }
.blk { display: flex; flex-direction: column }
.blk.grow { flex: 1 1 auto }
.perf { border-top: .6pt dashed #000; margin: 2.6mm 0 2.8mm; position: relative; height: 0; flex: none }
.perf::before, .perf::after { content: ''; position: absolute; top: -1.3mm; width: 2.2mm; height: 2.2mm; border: .6pt solid #000; border-radius: 50%; background: #fff }
.perf::before { left: -3.6mm } .perf::after { right: -3.6mm }

.bh { display: flex; align-items: center; gap: 2.2mm; margin-bottom: 2mm }
.bh .t { white-space: nowrap; flex: 1 }
.stb { flex: none; margin-left: auto; width: 10.4mm; height: 10.4mm; border: .7pt dashed #000; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 4.2pt; font-weight: 700; letter-spacing: .1em }
.n { display: inline-block; background: #000; color: #fff; font-weight: 700; font-size: 8pt; min-width: 5.2mm; height: 5.2mm; line-height: 5.2mm; text-align: center; padding: 0 1mm; flex: none }
.ic { display: block; width: 13mm; height: 13mm; margin: -1.6mm -.6mm; flex: none }
.bh .t b { display: block; font-size: 14pt; font-weight: 700; line-height: 1.02; letter-spacing: -.01em }
.bh .t i { display: block; font-size: 8pt; margin-top: .5mm }

.lead { margin: 0 0 2mm; font-size: 8.8pt }
.pt { display: block; font-family: 'Lora', serif; font-style: italic; font-size: 7pt; line-height: 1.15; margin-top: .3mm; font-weight: 400 }
.steps { margin: 0 0 .6mm; padding: 0 }
.stp { position: relative; padding-left: 6.2mm; margin-bottom: 1.1mm }
.sn { position: absolute; left: 0; top: .2mm; width: 4.2mm; height: 4.2mm; border: .7pt solid #000; border-radius: 50%; text-align: center; font-weight: 700; font-size: 6.8pt; line-height: 3.7mm }
.sx { font-size: 8.8pt; line-height: 1.2 }
.tag { display: inline-block; border: .6pt solid #000; font-size: 5.8pt; font-weight: 700; letter-spacing: .07em; padding: .35mm 1.2mm .25mm; line-height: 1.1; vertical-align: middle; margin-right: 1.6mm; white-space: nowrap }
.kt { margin-top: 1mm; border-bottom: .6pt solid #000 }
.kr { display: flex; border-top: .6pt solid #000; padding: 1.4mm 0; font-size: 8.8pt }
.kc { width: 17mm; flex: none; white-space: nowrap; padding-top: .5mm }

.frame { position: relative; border: .8pt solid #000; width: 100%; margin: 1.2mm 0 2.4mm }
.frame.sq { width: 21mm; height: 21mm; margin: 1mm 0 1mm }
.pc { position: absolute } .pc.tl { top: -.45mm; left: -.45mm } .pc.tr { top: -.45mm; right: -.45mm } .pc.bl { bottom: -.45mm; left: -.45mm } .pc.br { bottom: -.45mm; right: -.45mm }
.tp { position: absolute; top: -3mm } .tp.l { left: 5mm } .tp.r { right: 5mm } .tp.c { left: 7mm } .tp.c2 { left: 36mm; top: -3mm }

.lbl { display: inline-block; font-size: 6.2pt; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; border-bottom: 1.2pt solid #000; padding-bottom: .2mm; line-height: 1.1 }
.exr { display: flex; gap: 2.4mm; align-items: flex-start; margin: .6mm 0 2mm }
.exr .lbl { flex: none; margin-top: 1.1mm; min-width: 12mm }
.ex { font-family: 'Lora', serif; font-style: italic; font-size: 9.4pt; line-height: 1.2 }
.ex .exp { font-size: 7pt; margin-top: .2mm }
.ex2 { font-family: 'Lora', serif; font-size: 9.4pt; line-height: 7.6mm; white-space: nowrap } .ex2 .exp { font-style: italic; font-size: 7pt; line-height: 1.1; margin-top: -.6mm }
.exs { font-family: 'Lora', serif; font-size: 7.6pt; margin-top: 1.6mm; line-height: 1.2 }
.exs i, .note i { font-size: 7pt }
.yt { margin: .4mm 0 .6mm }
.cols { display: flex; gap: 3mm; font-size: 6.6pt; font-weight: 700; margin-top: 1.2mm }
.cols i { font-weight: 400; font-size: 6.4pt }
.row2 { display: flex; gap: 3mm; margin-top: 0 }
.ln { display: block; flex: 1; height: 7.4mm; border-bottom: .6pt solid #000 }
.wl { border-bottom: .6pt solid #000; width: 100% }
.fl { display: flex; align-items: flex-end; gap: 2mm; margin-top: .6mm }
.fl .fb { flex: none; line-height: 1.05; padding-bottom: 1mm }
.fb b { display: block; font-size: 7.2pt } .fb i { display: block; font-size: 6.6pt }
.fl.tp2 { margin-top: 1.2mm } .fl.tp2 .tag { margin-bottom: 1.2mm }
.fb2 { font-size: 7.2pt; font-weight: 700; margin-top: 1.4mm } .fb2 i { font-weight: 400; font-size: 6.6pt; margin-left: 1.2mm }

.sl { font-family: 'Lora', serif; font-size: 9.6pt; line-height: 8.4mm; white-space: nowrap }
.sl2 { font-family: 'Lora', serif; font-size: 9.6pt; line-height: 6.2mm; margin-top: 1.2mm }
.spt { font-family: 'Lora', serif; font-style: italic; font-size: 7pt; line-height: 1.1; margin: -.6mm 0 1mm }
.bk { display: inline-block; height: 4.3mm; border-bottom: .6pt solid #000 }

.rl { font-size: 6pt; letter-spacing: .09em; text-transform: uppercase; margin: 1.2mm 0 .8mm; line-height: 1; display: flex; gap: 1.6mm; align-items: baseline }
.rl b { font-weight: 700 } .rl i { text-transform: none; letter-spacing: 0; font-size: 6.6pt }
.mrow { display: flex; gap: 3.4mm }
.mb { flex: 1; height: 10.4mm; border: .8pt solid #000; background: #fff }
.mb.eic { background: #000; color: #fff; font-weight: 700; font-size: 8.6pt; display: flex; align-items: center; justify-content: center }
.mb.dash { border-style: dashed; font-size: 6.2pt; font-weight: 700; display: flex; align-items: center; justify-content: center; text-align: center; line-height: 1.1; padding: 0 1mm }
.legend { margin: 2mm 0 1.6mm; font-size: 6.6pt; display: flex; align-items: center; gap: 1.2mm; white-space: nowrap }
.legend i { font-size: 6.2pt }
.lg { display: inline-block; width: 3.4mm; height: 2.6mm; border: .7pt solid #000 } .lg.k { background: #000 } .lg.d { border-style: dashed; margin-left: 2mm }

.pick { display: flex; gap: 3mm; align-items: flex-start; margin-top: 1.4mm }
.cv .cap { font-size: 6.4pt; font-weight: 700; line-height: 1.05 } .cv .cap i { display: block; font-weight: 400; font-size: 6.2pt }
.pf { flex: 1; padding-top: .4mm }
.q { display: flex; gap: 2mm; align-items: flex-start; border: .8pt solid #000; border-radius: 3mm 3mm 3mm .6mm; padding: 1.8mm 2.4mm; margin-bottom: 1.8mm; font-family: 'Lora', serif; font-size: 9pt; line-height: 1.18; width: 90%; }
.q.r { margin-left: 10%; border-radius: 3mm 3mm .6mm 3mm; width: 90% }
.q .tag { margin-top: .6mm }

.polar { position: relative; flex: 1 1 auto; border: .8pt solid #000; padding: 3.2mm 3.2mm 0; display: flex; flex-direction: column; margin: 1.6mm 0 0 }
.polar .pin { flex: 1; border: .8pt solid #000 }
.pcap { height: 17mm; padding-top: 2.6mm; font-family: 'Lora', serif; font-size: 9.4pt; line-height: 6mm }
.pcap i { display: block; font-size: 7pt; line-height: 1.1 }

.sgrid { display: flex; flex-wrap: wrap; gap: 3.5mm 0; margin-top: 2mm }
.sc { width: 33.33%; display: flex; flex-direction: column; align-items: center; text-align: center; font-size: 6.8pt; line-height: 1.1 }
.so { width: 19mm; height: 19mm; border: .8pt solid #000; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-bottom: 1.2mm }
.si { width: 15.2mm; height: 15.2mm; border: .6pt dashed #000; border-radius: 50% }
.rep { font-size: 7.2pt; font-weight: 700; margin-top: 1.8mm; display: flex; align-items: center; gap: 2mm }
.rep i { font-weight: 400; font-size: 6.6pt }
.ci { display: inline-block; width: 4.6mm; height: 4.6mm; border: .7pt solid #000; border-radius: 50% }

.goal { margin-top: 2.4mm }
.gh { display: flex; align-items: center; justify-content: space-between; margin-bottom: 1mm }
.gc { font-size: 6.4pt; font-weight: 700 } .gc i { font-weight: 400; font-size: 6.2pt; margin-left: .8mm }
.chips { display: flex; gap: 1.6mm; margin: .8mm 0 .6mm }
.chip { flex: 1; border: .7pt solid #000; text-align: center; padding: 1mm .4mm .9mm; line-height: 1.05; font-size: 7.6pt; font-weight: 700 }
.chip i { display: block; font-weight: 400; font-size: 6.2pt; margin-top: .2mm }
.goal .tag { margin-bottom: .6mm }
.note { font-size: 7.2pt; margin-top: 1.2mm; line-height: 1.15 } .note i { display: block }
.sign { display: flex; gap: 3mm; align-items: flex-end; margin-top: auto; padding-top: 5mm }
.sg1 { flex: none; width: 22mm; line-height: 1.12 } .sg1 b { display: block; font-size: 7.6pt } .sg1 i { display: block; font-size: 6.4pt } .sg1 span { display: block; font-family: 'Lora', serif; font-size: 7.4pt; margin-top: .5mm }
.sg2 { flex: 1.5 } .sg3 { flex: 1 }
.sign small { display: block; font-size: 6.2pt; font-weight: 700 } .sign small i { font-weight: 400; font-size: 6pt }

.cvr { position: relative; flex: 1 }
.ctop { display: flex; justify-content: space-between; align-items: flex-start }
.seal { width: 21mm; height: 21mm; border: .9pt solid #000; border-radius: 50%; display: flex; align-items: center; justify-content: center; transform: rotate(-9deg); margin-top: -1mm }
.s2 { width: 17.6mm; height: 17.6mm; border: .6pt solid #000; border-radius: 50%; display: flex; flex-direction: column; align-items: center; justify-content: center; line-height: 1 }
.s2 small { font-size: 4.8pt; letter-spacing: .12em; font-weight: 700 } .s2 b { font-family: 'Lora', serif; font-style: italic; font-size: 10.4pt; line-height: 1.05 }
.cvr h1 { font-family: 'Lora', serif; font-style: italic; font-weight: 700; font-size: 40pt; line-height: .94; margin: 4.5mm 0 2.2mm; letter-spacing: -.02em }
.sub { font-size: 6.6pt; font-weight: 700; letter-spacing: .16em } .subpt { font-family: 'Lora', serif; font-style: italic; font-size: 8pt; margin: .8mm 0 3.6mm }
.label { border: .8pt dashed #000; border-radius: 3.2mm; padding: 2mm 3mm 1.2mm; margin-bottom: 3.2mm }
.lt { font-size: 7.8pt; font-weight: 700 } .lt i { font-weight: 400; font-size: 7pt; margin-left: 1.4mm }
.label .ln { height: 6.4mm }
.ticket { position: relative; display: flex; border: .8pt solid #000; border-radius: 1.6mm; margin-bottom: 4mm }
.ticket .tl { flex: 1; padding: 2mm 2.6mm; line-height: 1.12; border-right: .6pt dashed #000 } .ticket .tl b { display: block; font-size: 11.5pt } .ticket .tl span { display: block; font-size: 7.8pt } .ticket .tl i { display: block; font-size: 6.6pt; margin-top: .4mm }
.ticket .tr { width: 19mm; display: flex; flex-direction: column; align-items: center; justify-content: center; font-size: 5.8pt; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; gap: .8mm }
.so2 { width: 11mm; height: 11mm; border: .6pt dashed #000; border-radius: 50% }
.inside { font-size: 9.6pt; margin-bottom: 1.2mm; padding-bottom: 1.4mm; border-bottom: .8pt solid #000 } .inside i { font-size: 7.6pt }
.ir { display: flex; align-items: center; gap: 2.4mm; padding: 1.15mm 0; border-bottom: .6pt solid #000 }
.ir .n { font-size: 7pt; min-width: 4.6mm; height: 4.6mm; line-height: 4.6mm }
.ir .it { flex: 1; line-height: 1.05 } .it b { display: block; font-size: 7.6pt } .it i { display: block; font-size: 6.4pt }
.band { position: absolute; top: -3.5mm; bottom: -2.5mm; right: -7.1mm; width: 2.6mm; background: #000; border-radius: 1.3mm }
'''


def panel(cls, blocks, extra=""):
    return f'<div class="panel {cls}">' + perf().join(blocks) + extra + '</div>'


def folds():
    out = ''
    for x in (99, 198):
        out += f'<div class="fold" style="left:{x}mm;top:4.5mm"></div>'
        out += f'<div class="fold" style="left:{x}mm;top:202.5mm"></div>'
    return out


front = '<div class="page">' + folds() + \
    panel("p1", [b1(), b2()]) + panel("p2", [b3(), b4()]) + panel("p3", [b5(), b6()]) + '</div>'
back = '<div class="page">' + folds() + \
    panel("p1", [b7()]) + panel("p2", [b10()]) + \
    f'<div class="panel p3 cvp">{cover()}</div></div>'

import os
if os.environ.get("DEBUG"):
    CSS += '.blk.grow{flex:0 0 auto!important}.polar{flex:0 0 auto!important}.polar .pin{height:60mm}.sign{margin-top:0!important}@page{size:297mm 420mm}.page{height:420mm!important;overflow:visible!important}.panel{height:420mm!important}'
html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{front}{back}</body></html>'
open("holiday-log.html", "w").write(html)
HTML(string=html, base_url=".").write_pdf(OUT)
print("ok", OUT)
