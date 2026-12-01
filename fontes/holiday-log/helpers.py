#!/usr/bin/env python3
"""Holiday Log: folheto dobrável EIC (A4 paisagem, 3 painéis, preto puro)."""
import sys
from weasyprint import HTML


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


NOTES = {}


def hw(txt, rot=-4):
    if not txt:
        return ''
    return f'<span class="hw" style="transform:rotate({rot}deg)">{txt}</span>'


CUES = {}
CUR = [0]


def head(n, ic, title, pt, tilt=-5, stamp=True):
    CUR[0] = n
    st = '<span class="stb"><span>STAMP</span></span>' if stamp else ''
    note = hw(NOTES.get(n), -4 if n % 2 else 3) if n != 7 else ''
    return (f'<div class="bh"><span class="n">{n}</span>'
            f'<span class="ic">{icon(ic)}</span>'
            f'<div class="t"><b>{title}</b><i>{pt}</i></div>{note}{st}</div>')


def steps(items):
    out = '<div class="steps">'
    for i, (en, pt) in enumerate(items, 1):
        out += (f'<div class="stp"><span class="sn">{i}</span><div class="sx">{en}'
                f'<span class="pt">{pt}</span></div></div>')
    cue = CUES.get(CUR[0])
    if cue:
        out += f'<div class="cue">Try: {cue}</div>'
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
    rows = [items[i:i + 4] for i in range(0, len(items), 4)]
    return ''.join('<div class="chips">' + ''.join(
        f'<div class="chip">{en}<i>{pt}</i></div>' for en, pt in r) + '</div>' for r in rows)


def lines(n, h=7.4):
    return ''.join(f'<div class="wl" style="height:{h}mm"></div>' for _ in range(n))


_ORDER = ['sun', 'palm', 'flops', 'shades', 'icecream', 'camera', 'suitcase', 'boat', 'coconut', 'star', 'shell', 'castle']
STRIP = '<div class="strip">' + ''.join(f'<img src="doodles/{n}.png">' for n in _ORDER) + '</div>'


def cover(sub):
    idx = [("1", "How it works", "Como funciona", "compass"), ("2", "Found it", "Ache o inglês", "magnifier"),
           ("3", "My map", "Lugares onde eu estive", "pin"), ("4", "My pick", "Minha escolha", "headphones"),
           ("5", "Ask someone", "Pergunte a alguém", "bubbles"), ("6", "First time", "Pela primeira vez", "flag"),
           ("7", "My best moment", "Meu melhor momento", "polaroid"), ("8", "My goals for 2027", "Minhas metas para 2027", "signpost")]
    rows = ''.join(
        f'<div class="ir"><span class="n">{n}</span><div class="it"><b>{t}</b><i>{p}</i></div>{icon(ic, "6.6mm")}</div>'
        for n, t, p, ic in idx)
    return f'''<div class="cvr">
<div class="ctop"><img src="logo.png" style="height:17mm"><div class="seal"><div class="s2"><small>SUMMER</small><b>26·27</b><small>EIC</small></div></div></div>
<img class="ttl" src="title.png" alt="Holiday Log">
<div class="subrow"><div class="sub">{sub}</div><div class="hwc">{NOTES.get("cover", "")}</div></div>
<div class="subpt">Diário de férias</div>
<div class="label"><div class="lt">This log belongs to<i>Este diário é de</i></div>
<div class="fl"><span class="fb"><b>Name</b></span><span class="ln"></span></div>
<div class="fl"><span class="fb"><b>Class</b></span><span class="ln"></span></div></div>
<div class="ticket"><div class="tl"><b>Bring it back</b><span>in the first week of class.</span><i>Traga na primeira semana de aula.</i></div>
<div class="tr"><div class="so2"></div><small>Received</small></div></div>
<div class="inside"><b>Inside</b> <i>Neste folheto</i></div>
{rows}
{STRIP}</div>'''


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
.panel.cvp { padding-right: 13.5mm }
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
.cue { font-family: 'Caveat', cursive; font-weight: 700; font-size: 12.5pt; line-height: 1; text-align: right; margin: .4mm 0 .2mm; transform: rotate(-1.5deg) }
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
.mrow { display: flex; gap: 3.4mm; margin-bottom: 2.1mm }
.mb { flex: 1; height: 10.6mm; border: .8pt solid #000; background: #fff }
.mb.eic { background: #000; color: #fff; font-weight: 700; font-size: 8.6pt; display: flex; align-items: center; justify-content: center }
.mb.dash { border-style: dashed; font-size: 6.2pt; font-weight: 700; display: flex; align-items: center; justify-content: center; text-align: center; line-height: 1.1; padding: 0 1mm }
.mb.ex1 { position: relative; display: flex; align-items: center; justify-content: center }
.mb.ex1 span { font-family: 'Caveat', cursive; font-weight: 700; font-size: 14pt; transform: rotate(-4deg) }
.mb.ex1 small { position: absolute; left: 1mm; top: .6mm; font-size: 4.8pt; font-weight: 700; letter-spacing: .06em; text-transform: uppercase }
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
.gh .gh-hint { flex: 1; text-align: center; font-family: 'Caveat', cursive; font-weight: 700; font-size: 12.5pt; line-height: 1; transform: rotate(-2deg); white-space: nowrap }
.gc { font-size: 6.4pt; font-weight: 700 } .gc i { font-weight: 400; font-size: 6.2pt; margin-left: .8mm }
.chips { display: flex; gap: 1.6mm; margin: .8mm 0 .6mm }
.chips + .chips { margin-top: 0 }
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
.ir { display: flex; align-items: center; gap: 2.4mm; border: .7pt solid #000; border-radius: 1.2mm 4mm 4mm 1.2mm; margin: 0 0 .6mm; padding: .45mm 2.2mm .45mm .9mm }
.ir .n { font-size: 7pt; min-width: 5mm; height: 5mm; line-height: 5mm; text-align: center; border-radius: 50% }
.ir .it { flex: 1; line-height: 1.05 } .it b { display: block; font-size: 7.6pt } .it i { display: block; font-size: 6.4pt }
.strip { position: absolute; top: -1mm; right: -9.5mm; width: 8mm; height: 195mm; display: flex; flex-direction: column; align-items: center; justify-content: space-between }
.strip::before { content: ''; position: absolute; left: 50%; top: 0; bottom: 0; border-left: .9pt dotted #000; transform: translateX(-50%) }
.strip img { position: relative; background: #fff; padding: 1.2mm .6mm; max-width: 8mm; max-height: 10mm; width: auto; height: auto; display: block; box-sizing: content-box }
.band { position: absolute; top: -3.5mm; bottom: -2.5mm; right: -7.1mm; width: 2.6mm; background: #000; border-radius: 1.3mm }

@font-face { font-family: 'Caveat'; font-weight: 700; src: url(fonts/caveat-latin-700-normal.woff2) }
.hw { font-family: 'Caveat', cursive; font-weight: 700; font-size: 12.5pt; line-height: 1; white-space: nowrap; margin-left: auto; margin-right: 1.8mm; display: inline-block }
.hw + .stb { margin-left: 0 }
.rep .hw { margin-left: auto; margin-right: 0; font-size: 13pt }
.hwc { position: absolute; right: 0; top: -1.6mm; font-family: 'Caveat', cursive; font-weight: 700; font-size: 15pt; line-height: .95; transform: rotate(-4deg); white-space: nowrap }
.subrow { position: relative }
.ttl { display: block; width: 71mm; margin: 4mm 0 2.4mm -1mm }
.ex { font-family: 'Caveat', cursive !important; font-style: normal !important; font-weight: 700; font-size: 12pt !important; line-height: 1 }
.ex .exp { font-family: 'Lora', serif; font-style: italic; font-weight: 400; font-size: 7pt }
.exs { font-family: 'Caveat', cursive !important; font-weight: 700; font-size: 11.5pt !important; line-height: 1.05 }
.exs i { font-family: 'Lora', serif; font-weight: 400; font-size: 7pt }
'''



def mapbox(kind="", txt=""):
    return f'<div class="mb {kind}">{txt}</div>'


def panel(cls, blocks, extra=""):
    return f'<div class="panel {cls}">' + perf().join(blocks) + extra + '</div>'


def folds():
    out = ''
    for x in (99, 198):
        out += f'<div class="fold" style="left:{x}mm;top:4.5mm"></div>'
        out += f'<div class="fold" style="left:{x}mm;top:202.5mm"></div>'
    return out


def assemble(f1, f2, f3, b1_, b2_, cover_html, out, html_out="/tmp/_v.html", extra_css=""):
    front = '<div class="page">' + folds() + panel("p1", f1) + panel("p2", f2) + panel("p3", f3) + '</div>'
    back = '<div class="page">' + folds() + panel("p1", b1_) + panel("p2", b2_) + \
        f'<div class="panel p3 cvp">{cover_html}</div></div>'
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra_css}</style></head><body>{front}{back}</body></html>'
    open(html_out, "w").write(html)
    HTML(string=html, base_url="/home/claude/holiday/").write_pdf(out)
    return html


def b_map(ex="Santos"):
    first = f'<div class="mb ex1"><span>{ex}</span><small>example</small></div>'
    r1 = first + mapbox() * 3
    r2 = mapbox() * 4
    r3 = mapbox() * 4
    r4 = mapbox() * 2 + mapbox("dash", "Next stop 2027?") + mapbox("eic", "EIC")
    return f'''<div class="mrow">{r1}</div><div class="mrow">{r2}</div><div class="mrow">{r3}</div><div class="mrow">{r4}</div>
<div class="legend"><span class="lg k"></span>Start: EIC <span class="lg d"></span>Next stop: 2027<i> · Início: EIC · Próxima parada: 2027</i></div>'''


def sign_row():
    return '''<div class="sign"><div class="sg1"><b>My promise</b><i>Minha promessa</i><span>I’ll do my best.</span></div>
<div class="sg2"><span class="ln"></span><small>Signed <i>Assinatura</i></small></div>
<div class="sg3"><span class="ln"></span><small>Date <i>Data</i></small></div></div>'''


def fb2(en, pt, keep=False):
    k = ' keep' if keep else ''
    return f'<div class="fb2{k}"><b>{en}</b><i>{pt}</i></div>'


IDX = [("1", "How it works", "Como funciona", "compass"), ("2", "Found it", "Ache o inglês", "magnifier"),
       ("3", "My map", "Lugares onde eu estive", "pin"), ("4", "My pick", "Minha escolha", "headphones"),
       ("5", "Ask someone", "Pergunte a alguém", "bubbles"), ("6", "First time", "Pela primeira vez", "flag"),
       ("7", "My best moment", "Meu melhor momento", "polaroid"),
       ("8", "My goals for 2027", "Minhas metas para 2027", "signpost")]

