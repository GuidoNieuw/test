"""Bouwt nieuwlaats-spelen.html: zet de lettertypes in het bestand zodat de app offline werkt."""
from pathlib import Path
hier = Path(__file__).parent
bron = (hier / 'app.html').read_text(encoding='utf-8')
fonts = (hier / 'fonts' / 'fonts.css').read_text(encoding='utf-8')
assert '/*@@FONTS@@*/' in bron
(hier.parent / 'nieuwlaats-spelen.html').write_text(bron.replace('/*@@FONTS@@*/', fonts), encoding='utf-8')
print('gebouwd: spelavond/nieuwlaats-spelen.html')
