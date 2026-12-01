#!/usr/bin/env python3
"""Holiday Log · Teens 3-4: frases completas, opinião, plano."""
import sys
import helpers
from helpers import *
helpers.CUES.update({3: 'What I liked most was…', 4: 'I’d recommend it because…', 5: 'She told me that…', 6: 'I’d never… before', 7: 'First… Then… In the end…'})
helpers.NOTES.update({1: "make it yours!", 2: "notice everything!", 3: "where have you been?", 4: "be honest!", 5: "be curious!", 6: "push yourself!", 7: "tell it well!", 8: "think big!", "cover": "have a great summer!"})

OUT = sys.argv[1] if len(sys.argv) > 1 else "holiday-log-teens-3-4.pdf"
# Teens 5-6 leem o inglês: nenhum português
EXTRA = """
.mb { height: 10mm !important }
.bh .t i, .fb i, .fb2 i, .legend i, .sg1 i, .sign small i, .gc i, .rep i, .note i,
.inside i, .it i, .lt i, .subpt, .cols i, .pt, .spt { display: none !important }
.sub { margin-bottom: 5mm }
.ex { font-style: italic }
"""


def b1():
    return f'''<div class="blk">{head(1, "compass", "How it works", "Como funciona", -4, False)}
{steps([("Complete the missions. Draw, stick and write.", "Complete as missões. Desenhe, cole e escreva."),
        ("Bring it back in the first week of class.", "Traga na primeira semana de aula."),
        ("Your teacher stamps each mission.", "O professor carimba cada missão.")])}
<div class="kt">
<div class="kr"><div class="kc">{tag("WRITE")}</div><div class="kx">Three or four sentences per mission.<span class="pt">De três a cinco frases por missão.</span></div></div>
<div class="kr"><div class="kc">{tag("STICK")}</div><div class="kx">Something real: a ticket, a label, a photo.<span class="pt">Algo real: ingresso, rótulo, foto.</span></div></div>
<div class="kr"><div class="kc">{tag("SPEAK")}</div><div class="kx">Be ready to talk about it for one minute.<span class="pt">Esteja pronto para falar por um minuto.</span></div></div>
</div>
</div>'''


def b2():
    return f'''<div class="blk">{head(2, "magnifier", "Found it", "Ache o inglês", 4)}
{steps([("Collect three bits of real English: a label, a sign, a lyric, a post.", "Reúna três trechos de inglês real: rótulo, placa, letra, post."),
        ("Stick them or copy them here.", "Cole ou copie aqui.")])}
<div class="frame" style="height:34mm;margin-top:3.4mm">{tape("l", -5)}{tape("r", 4)}</div>
{ex("“Pre-order now”, on a store window.", "Pré-venda agora.")}
{turn()}
<div class="cols"><span style="flex:1.6">The phrase <i>A frase</i></span><span style="flex:1">Where I saw it <i>Onde eu vi</i></span></div>
<div class="row2"><span class="ln" style="flex:1.6"></span><span class="ln" style="flex:1"></span></div>
<div class="row2"><span class="ln" style="flex:1.6"></span><span class="ln" style="flex:1"></span></div>
<div class="row2"><span class="ln" style="flex:1.6"></span><span class="ln" style="flex:1"></span></div>
<div class="row2"><span class="ln" style="flex:1.6"></span><span class="ln" style="flex:1"></span></div>
{fb2("Which one sounds the most natural? Why?", "Qual soa mais natural? Por quê?")}
{lines(1, 7)}
</div>'''


def b3():
    return f'''<div class="blk">{head(3, "pin", "My map", "Lugares onde eu estive", 5)}
{steps([("Mark the places you went to this year.", "Marque os lugares aonde você foi este ano."),
        ("Start at EIC. Connect them with a pen.", "Comece na EIC. Ligue com a caneta.")])}
{b_map()}
{field("The place I’d go back to", "O lugar para onde eu voltaria")}
{fb2("Why? Tell the story in two sentences.", "Por quê? Conte a história em duas frases.")}
{lines(3, 7)}
</div>'''


def b4():
    return f'''<div class="blk">{head(4, "headphones", "My pick", "Minha escolha", -5)}
{steps([("Pick something in English you’d recommend. Circle one.", "Escolha algo em inglês que você recomendaria. Circule um.")])}
{chips([("song", "música"), ("series", "série"), ("podcast", "podcast"), ("game", "jogo")])}
{field("Title", "Título")}
{field("A line I can’t forget", "Uma frase que não esqueço")}
{fb2("Why should others try it? Two sentences.", "Por que os outros deveriam experimentar? Duas frases.")}
{lines(3, 7)}
</div>'''


def b5():
    return f'''<div class="blk">{head(5, "bubbles", "Ask someone", "Pergunte a alguém", 4)}
{steps([("Ask someone in your family or a friend.", "Pergunte a alguém da família ou a um amigo."),
        ("Write their answer. Then tell it back in English.", "Escreva a resposta. Depois conte em inglês.")])}
<div class="q" style="width:100%"><div>What was the hardest thing you did this year?<span class="pt">Qual foi a coisa mais difícil que você fez este ano e o que aprendeu?</span></div></div>
{field("I asked", "Eu perguntei para")}
{fb2("Their answer", "A resposta")}
{lines(3, 7)}
{fb2("My reaction, in English", "Minha reação, em inglês")}
{lines(2, 7)}
</div>'''


def b6():
    return f'''<div class="blk">{head(6, "flag", "First time", "Pela primeira vez", -4)}
{steps([("Write about something you did for the first time. Add a sketch if you like.", "Escreva sobre algo que você fez pela primeira vez. Se quiser, faça um desenho.")])}
<div class="frame" style="height:28mm">{corners()}</div>
{fb2("What happened?", "O que aconteceu?")}
{lines(2, 6.8)}
{fb2("What did you learn?", "O que você aprendeu?")}
{lines(2, 6.8)}
</div>'''


def b7():
    return f'''<div class="blk grow">{head(7, "polaroid", "My best moment", "Meu melhor momento", 5)}
{steps([("Draw the best moment of your holidays. Make it big!", "Desenhe o melhor momento das suas férias. Capriche!"),
        ("Tell it to the class in 30 seconds. Practice it out loud three times.", "Conte para a turma em 30 segundos. Treine em voz alta três vezes.")])}
<div class="polar" style="margin-top:3.2mm">{tape("c2", -3)}
<div class="pin"></div>
<div class="pcap" style="height:25mm"><span>This is the moment when</span><div class="wl" style="height:6.4mm"></div><div class="wl" style="height:6.4mm"></div></div></div>
<div class="rep">Out loud <span class="ci"></span><span class="ci"></span><span class="ci"></span><i>em voz alta</i>{hw(helpers.NOTES.get(7), -3)}</div>
</div>'''


HINTS = {'ENGLISH': 'I plan to…', 'A PLACE': 'I’m going to…', 'SOMETHING NEW': 'I’d like to…', 'MY OWN': 'I want to…'}


def tgoal(tg, opts=None, n=2):
    c = '<span class="gc">Circle one <i>circule um</i></span>' if opts else ''
    return f'''<div class="goal"><div class="gh">{tag(tg)}<span class="gh-hint">{HINTS.get(tg, '')}</span>{c}</div>
{chips(opts) if opts else ''}
{fb2("My goal and my plan: what, and when?", "Minha meta e meu plano: o quê, e quando?")}{lines(n, 6.2)}</div>'''


def b8():
    return f'''<div class="blk grow">{head(8, "signpost", "My goals for 2027", "Minhas metas para 2027", -4, False)}
<p class="lead">Next stop: 2027. Circle an idea, or invent your own. Then write the goal and the plan.<span class="pt">Próxima parada: 2027. Circule uma ideia e escreva a meta e o plano.</span></p>
{tgoal("ENGLISH", [("speak", "falar"), ("listen", "ouvir"), ("read", "ler"), ("write", "escrever"), ("watch", "assistir"), ("sing", "cantar"), ("think in English", "pensar em inglês"), ("sound natural", "soar natural")])}
{tgoal("A PLACE", [("beach", "praia"), ("mountains", "montanha"), ("big city", "cidade grande"), ("countryside", "campo"), ("another country", "outro país"), ("a festival", "um festival"), ("a museum", "um museu"), ("close to home", "perto de casa")])}
{tgoal("SOMETHING NEW", [("sport", "esporte"), ("music", "música"), ("food", "comida"), ("game", "jogo"), ("art", "arte"), ("tech", "tecnologia"), ("a skill", "uma habilidade"), ("a job", "um trabalho")])}
{tgoal("MY OWN", None, 2)}
{sign_row()}
</div>'''


if __name__ == "__main__":
    assemble([b1(), b2()], [b3(), b4()], [b5(), b6()], [b7()], [b8()],
             cover("SUMMER 2026–27 · TEENS 3–4"), OUT, "/tmp/teens34.html", EXTRA)
    print("ok", OUT)
