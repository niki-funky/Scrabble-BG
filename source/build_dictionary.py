"""Generate playable lowercase Bulgarian wordforms from bgOffice Hunspell data.
Only simple SFX directives are present in this source version. No guessing
additional forms, capitalization, compounds or spelling suggestions.
"""
from pathlib import Path
from collections import defaultdict
import re, json
root = Path(__file__).parent
rules = defaultdict(list)
for line in (root/'bg_BG.aff').read_text(encoding='utf-8').splitlines():
    p=line.split()
    if len(p)==5 and p[0]=='SFX':
        _, flag, cut, add, cond=p
        cut='' if cut=='0' else cut
        add='' if add=='0' else add
        assert '/' not in add
        rules[flag].append((cut,add,re.compile(cond+'$')))
words=set()
valid=lambda w: bool(re.fullmatch(r'[а-я]{2,15}',w))
for entry in (root/'bg_BG.dic').read_text(encoding='utf-8').splitlines()[1:]:
    stem, _, flags=entry.partition('/')
    if not re.fullmatch(r'[а-я]+',stem): continue
    if valid(stem): words.add(stem)
    for flag in flags:
        for cut,add,cond in rules[flag]:
            if stem.endswith(cut) and cond.search(stem):
                w=(stem[:-len(cut)] if cut else stem)+add
                if valid(w): words.add(w)
# Explicit override: no acceptance of known misspelling.
words.discard('имено')
words.add('именно')
assert 'именно' in words and 'имено' not in words
for w in ('дума','думи','игра','играта','книга','книгата','играя','български','вода'):
    print(w,w in words)
out=sorted(words)
(root/'dictionary.txt').write_text('\n'.join(out)+'\n',encoding='utf-8')
print(f'{len(out):,} words; {sum(len(w) for w in out):,} characters')
