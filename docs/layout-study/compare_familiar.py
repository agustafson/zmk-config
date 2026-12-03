#!/usr/bin/env python3
"""Compare specific 13+13 alternatives on the saved letter-pair snapshot."""
import csv
from pathlib import Path

data = Path(__file__).with_name('letter-bigrams.tsv')
with data.open() as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
corpora = ('english', 'go', 'typescript', 'javascript')
weights = (.90, .05, .025, .025)
totals = {name: sum(float(row[name]) for row in rows) for name in corpora}
pairs = {row['pair']: sum(weight * float(row[name]) / totals[name]
                          for weight, name in zip(weights, corpora)) for row in rows}
# Physical order: L top 4 / home 5 / bottom 4, then R top 4 / home 5 / bottom 4.
fingers = [0,1,2,3, 0,1,2,3,3, 0,1,2,3, 4,5,6,7, 4,4,5,6,7, 4,5,6,7]
qwerty = {'Q':0,'W':1,'E':2,'R':3,'A':4,'S':5,'D':6,'F':7,'G':8,
          'Z':9,'X':10,'C':11,'V':12,'U':13,'I':14,'O':15,'P':16,
          'H':17,'J':18,'K':19,'L':20,'M':22}
layouts = {
    'Current DH': 'QWFPARSTGZXCDLUYKMNEIOHJBV',
    'G/H balanced': 'QWFDARSTGZXCVLUYKHNEIOMJPB',
    'B/J swapped': 'QWFDARSTGZXCVLUYKHNEIOMBPJ',
    'QWERTY P': 'QWFDARSTGZXCVLUYPHNEIOMJBK',
    'J K bottom': 'QWFDARSTGZXCVLUYPHNEIOMBJK',
    'J K L P top': 'QWFDARSTGZXCVJKLPHNEIOMUBY',
    'Keep DH P': 'QWFPARSTGZXCVLUYKHNEIOMJBD',
}
for name, keys in layouts.items():
    assert len(keys) == len(set(keys)) == 26
    assigned = {letter: fingers[index] for index, letter in enumerate(keys)}
    same = sum(value for pair, value in pairs.items()
               if pair[0] != pair[1] and assigned[pair[0]] == assigned[pair[1]])
    retained = ''.join(letter for letter, index in qwerty.items() if keys[index] == letter)
    moved = sum(a != b for a, b in zip(keys, layouts['Current DH']))
    print(f'{name:14} SFB={same * 100:.3f}%  QWERTY={len(retained):2} '
          f'({retained})  positions changed from DH={moved}')
