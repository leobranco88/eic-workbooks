# Holiday Log: fontes

Folheto dobrável de férias da EIC (Kids e Teens 1-6). Gera os 6 PDFs com WeasyPrint.

- `helpers.py`: módulo comum (capa, blocos, mapa, faixa de doodles, lista Inside).
- `kids12.py`, `kids34.py`, `kids56.py`, `teens12.py`, `teens34.py`, `teens56.py`: conteúdo de cada versão. Rodar `python3 kids12.py holiday-log-kids-1-2.pdf` (idem para os outros).
- `check.py`: mede o fim do conteúdo de cada painel. Tem que ser no máximo 203 mm.
- `title.png`, `logo.png`, `doodles/`, `icons/`, `fonts/`: imagens e fonte (Caveat 700).
- `card/card.html`: card para os grupos de pais (1080x1350). Gerar o PNG com
  `google-chrome --headless=new --window-size=1080,1350 --screenshot=card.png file://$PWD/card.html`.
  `card/cover.png` é a capa recortada sem o nível.

PDFs e card publicados em `public/holiday-log/` (card dos pais em `pais/card-pais.png`).
