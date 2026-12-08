"""Bouwt de app en de uitnodiging: zet de lettertypes in de bestanden zodat ze offline werken."""
from pathlib import Path
hier = Path(__file__).parent
fonts = (hier / 'fonts' / 'fonts.css').read_text(encoding='utf-8')
for bron, doel in [('app.html', 'nieuwlaats-spelen.html'), ('uitnodiging.html', 'uitnodiging-spelers.html')]:
    tekst = (hier / bron).read_text(encoding='utf-8')
    assert '/*@@FONTS@@*/' in tekst
    (hier.parent / doel).write_text(tekst.replace('/*@@FONTS@@*/', fonts), encoding='utf-8')
    print('gebouwd: spelavond/' + doel)
