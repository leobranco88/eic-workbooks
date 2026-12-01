#!/usr/bin/env python3
"""Holiday Log · Kids 1-2: desenhar, circular, escrever uma palavra."""
import sys
import helpers
from helpers import *
helpers.CUES.update({3: 'I went to the…', 4: 'I like…', 5: 'It’s…', 6: 'I rode… I ate…', 7: 'It was fun!'})
helpers.NOTES.update({1: "have fun!", 2: "look around!", 3: "where did you go?", 4: "your favorite!", 5: "ask away!", 6: "be brave!", 7: "you can do it!", 8: "dream big!", "cover": "have a great summer!"})

OUT = sys.argv[1] if len(sys.argv) > 1 else "holiday-log-kids-1-2.pdf"
# Português só no essencial: instruções, opções, traduções de exemplo e a logística da capa
EXTRA = """
.mb { height: 10mm !important }
.bh .t i, .fb i, .fb2:not(.keep) i, .legend i, .sg1 i, .sign small i, .gc i, .rep i, .note i,
.inside i, .it i, .lt i, .subpt, .cols i { display: none !important }
.sub { margin-bottom: 5mm }
"""


def b1():
    return f'''<div class="blk">{head(1, "compass", "How it works", "Como funciona", -4, False)}
{steps([("Do the missions. Draw and write a word.", "Faça as missões. Desenhe e escreva uma palavra."),
        ("Bring it back in the first week of class.", "Traga na primeira semana de aula."),
        ("Your teacher stamps each mission.", "O professor carimba cada missão.")])}
<div class="kt">
<div class="kr"><div class="kc">{tag("DRAW")}</div><div class="kx">Draw it.<span class="pt">Desenhe.</span></div></div>
<div class="kr"><div class="kc">{tag("CIRCLE")}</div><div class="kx">Circle it.<span class="pt">Circule.</span></div></div>
<div class="kr"><div class="kc">{tag("WRITE")}</div><div class="kx">Write a word.<span class="pt">Escreva uma palavra.</span></div></div>
</div>
<div class="exs" style="margin-top:2mm">Ask a grown-up to help you. <i>Peça ajuda a um adulto.</i></div>
</div>'''


def b2():
    return f'''<div class="blk">{head(2, "magnifier", "Found it", "Ache o inglês", 4)}
{steps([("Look for English on a label, a sign or a toy.", "Procure inglês em um rótulo, uma placa ou um brinquedo."),
        ("Stick it or draw it here.", "Cole ou desenhe aqui.")])}
<div class="frame" style="height:32mm;margin-top:3.4mm">{tape("l", -5)}{tape("r", 4)}</div>
{ex("“Stop”, on a sign.", "Pare.")}
{turn()}
{field("Word", "Palavra")}
{field("Word", "Palavra")}
{fb2("Where did you see it? Circle one.", "Onde você viu? Circule um.", True)}
{chips([("street", "rua"), ("toy", "brinquedo"), ("TV", "TV"), ("game", "jogo")])}
</div>'''


def b3():
    return f'''<div class="blk">{head(3, "pin", "My map", "Lugares onde eu estive", 5)}
{steps([("Draw or write the places you went to.", "Desenhe ou escreva os lugares aonde você foi."),
        ("Start at EIC. Draw a line.", "Comece na EIC. Desenhe uma linha.")])}
{b_map()}
{ex("the beach", "a praia")}
{turn_in("I went to the " + bk(32) + ".", "Eu fui a ___.")}
</div>'''


def b4():
    return f'''<div class="blk">{head(4, "headphones", "My pick", "Minha escolha", -5)}
{steps([("Pick one thing in English that you like.", "Escolha uma coisa em inglês de que você gosta."),
        ("Circle one.", "Circule uma.")])}
{chips([("song", "música"), ("series", "série"), ("game", "jogo"), ("video", "vídeo")])}
<div class="pick">
<div class="cv"><div class="frame sq" style="width:23mm;height:23mm">{corners()}</div><div class="cap">Draw the cover<i>Desenhe a capa</i></div></div>
<div class="pf">
{field("Title", "Título")}
{field("A word I heard", "Uma palavra que ouvi")}
<div class="exs">Example: “Go!” <i>Vai!</i></div>
</div></div>
</div>'''


def b5():
    return f'''<div class="blk">{head(5, "bubbles", "Ask someone", "Pergunte a alguém", 4)}
{steps([("Ask someone in your family.", "Pergunte a alguém da sua família."),
        ("Draw or write the answer.", "Desenhe ou escreva a resposta.")])}
<div class="q" style="width:100%"><div>What’s your favorite food?<span class="pt">Qual é a sua comida favorita?</span></div></div>
{field("I asked", "Eu perguntei para")}
{fb2("The answer", "A resposta")}
<div class="frame" style="height:30mm;margin:1mm 0 1mm">{corners()}</div>
{field("In English", "Em inglês")}
</div>'''


def b6():
    return f'''<div class="blk">{head(6, "flag", "First time", "Pela primeira vez", -4)}
{steps([("Draw something you did for the first time.", "Desenhe algo que você fez pela primeira vez.")])}
<div class="frame" style="height:40mm">{corners()}</div>
{ex("“horse”", "cavalo")}
{turn_in("A word for my drawing: " + bk(26), "Uma palavra para o meu desenho.")}
</div>'''


def b7():
    return f'''<div class="blk grow">{head(7, "polaroid", "My best moment", "Meu melhor momento", 5)}
{steps([("Draw the best moment of your holidays. Make it big!", "Desenhe o melhor momento das suas férias. Capriche!"),
        ("Show it to the class. Say it three times.", "Mostre para a turma. Diga três vezes.")])}
<div class="polar" style="margin-top:3.2mm">{tape("c2", -3)}
<div class="pin"></div>
<div class="pcap"><span>This is {bk(40)}.</span><i>Este é ___.</i></div></div>
<div class="rep">Out loud <span class="ci"></span><span class="ci"></span><span class="ci"></span><i>em voz alta</i>{hw(helpers.NOTES.get(7), -3)}</div>
</div>'''


def kgoal(tg, opts):
    return f'''<div class="goal"><div class="gh">{tag(tg)}<span class="gc">Circle one <i>circule um</i></span></div>
{chips(opts)}
<div class="frame" style="height:22mm;margin:1.4mm 0 .6mm">{corners()}</div>
{field("My goal", "Minha meta")}</div>'''


def b8():
    return f'''<div class="blk grow">{head(8, "signpost", "My goals for 2027", "Minhas metas para 2027", -4, False)}
<p class="lead">Next stop: 2027. Circle an idea. Draw it.<span class="pt">Próxima parada: 2027. Circule uma ideia. Desenhe.</span></p>
{kgoal("ENGLISH", [("speak", "falar"), ("listen", "ouvir"), ("read", "ler"), ("write", "escrever")])}
{kgoal("A PLACE", [("beach", "praia"), ("mountains", "montanha"), ("big city", "cidade grande"), ("another country", "outro país")])}
{kgoal("SOMETHING NEW", [("sport", "esporte"), ("music", "música"), ("food", "comida"), ("game", "jogo")])}
{sign_row()}
</div>'''


if __name__ == "__main__":
    assemble([b1(), b2()], [b3(), b4()], [b5(), b6()], [b7()], [b8()],
             cover("SUMMER 2026–27 · KIDS 1–2"), OUT, "/tmp/kids12.html", EXTRA)
    print("ok", OUT)
