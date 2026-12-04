#!/usr/bin/env python3
"""Check the physical layout and important relationships in the drawing."""
from pathlib import Path
import xml.etree.ElementTree as ET
import yaml

data = yaml.safe_load((Path(__file__).resolve().parent / 'keymap.yaml').read_text())
layers = data['layers']
tap = lambda key: key.get('t', '') if isinstance(key, dict) else key
assert all(len(keys) == 38 for keys in layers.values())
assert [tap(k) for k in layers['Base'][:10]] == ['Q','W','F','D','','','L','U','Y','K']
assert [tap(k) for k in layers['Base'][10:20]] == list('ARSTGHNEIO')
assert [tap(k) for k in layers['Base'][21:31]] == ['Z','X','C','V','','','M','J','P','B']
for index in list(range(20)) + list(range(21, 31)):
    assert tap(layers['Base'][index]) == tap(layers['Tap'][index])
# The four excluded diagonal index positions stay blank on every layer.
assert all(not tap(keys[i]) for keys in layers.values() for i in (4, 5, 25, 26))
assert [combo['p'] for combo in data['combos']] == [[1,2],[2,3],[6,7],[7,8],[23,24],[22,23,24],[27,28],[28,29]]
assert [combo['k'] for combo in data['combos']] == [',','.','?','\\','`','Fence',"'",'"']
assert all(combo.get('l') == ['Base'] for combo in data['combos'])
assert layers['Base'][32]['t'] == 'Magic' and layers['Base'][32]['h'] == 'Shift'
assert layers['Base'][33] == {'t':'Bspc','h':'Nav'}
assert layers['Base'][36] == {'t':'Space','h':'Num'}
for pos, number, shifted in [(22,'1','!'),(23,'2','@'),(24,'3','#'),
                              (11,'4','$'),(12,'5','%'),(13,'6','^'),
                              (1,'7','&'),(2,'8','*'),(3,'9','('),(33,'0',')')]:
    assert layers['Num'][pos] == {'t':number,'s':shifted}
assert layers['Num'][17] == 'Shift' and layers['Num'][32]['h'] == 'Shift'
assert [layers['Num'][i] for i in (0,10,21,34)] == ['+','-','/','.']
assert all(not tap(layers['Num'][i]) for i in list(range(5,10)) + list(range(26,31)))
assert [tap(k) for k in layers['Num'][16:20]] == ['Cmd','Shift','Opt','Ctrl']
assert layers['Nav'][3] == 'PgUp' and layers['Nav'][14] == 'PgDn'
assert all(not tap(layers['Nav'][i]) for i in (0,1,9,21,22,23,24))
assert layers['Mouse'][3] == 'Scroll Up' and layers['Mouse'][14] == 'Scroll Down'
assert layers['Nav'][6:9] == ['Line start','Up','Line end']
assert layers['Nav'][15:19] == ['Redo','Left','Down','Right']
assert layers['Mouse'][16:19] == ['Mouse Left','Mouse Down','Mouse Right']
assert layers['Nav'][27:31] == layers['Mouse'][27:31] == ['Paste','Copy','Cut','Undo']
assert [tap(k) for k in layers['Sym'][:4]] == ['[',']','(',')']
assert [tap(k) for k in layers['Sym'][10:15]] == [',','.','/',';','\\']
assert [tap(k) for k in layers['Sym'][21:25]] == ["'",'-','=','`']
assert layers['Sym'][12]['s'] == '?' and layers['Sym'][21]['s'] == '"'
assert layers['Fun'][14] == 'Fence'
assert layers['Fun'][6] == 'Vol +' and layers['Fun'][15] == 'Mute'
assert layers['Fun'][27:31] == ['Vol -','','Base 2×','Lock Media 2×']
assert all(layers['Media'][i]['s'] == 'Clear' for i in range(27,31))
assert 'Extra' not in layers
# The compact reference must show precisely the four frequently used layers.
essential = ET.parse(Path(__file__).resolve().parent / 'miryoku-essential.svg').getroot()
labels = [''.join(node.itertext()) for node in essential.iter('{http://www.w3.org/2000/svg}text')
          if 'label' in node.get('class', '').split()]
assert labels == ['Base', 'Num', 'Sym', 'Nav'], labels
print('PASS: 13+13 geometry, thumbs, punctuation, navigation and controls')
