from pathlib import Path
import gzip

root = Path(__file__).parent
template = (root/'game.template.html').read_text(encoding='utf-8')
with gzip.open(root/'dictionary-modes.txt.gz', 'rt', encoding='utf-8') as f:
    words = f.read()
(root.parent/'Slovo.html').write_text(template.replace('__DICTIONARY__',words), encoding='utf-8')
