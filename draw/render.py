#!/usr/bin/env python3
"""Render diagrams from the actual Miryoku Totem ZMK keymap."""
from pathlib import Path
from io import StringIO
import os, subprocess, sys, copy, re
import xml.etree.ElementTree as ET
import yaml
from keymap_drawer.config import Config
from keymap_drawer.draw import KeymapDrawer
import cairosvg

root=Path(__file__).resolve().parents[1]
os.chdir(root)
subprocess.run([sys.executable,'-m','keymap_drawer','-c','draw/config.yaml','parse','-z','config/totem.keymap','-o','draw/keymap.yaml'],check=True)
data=yaml.safe_load((root/'draw/keymap.yaml').read_text())
assert all(len(keys)==38 for keys in data['layers'].values())
assert [c['p'] for c in data['combos']]==[[1,2],[2,3],[6,7],[7,8],[23,24],[22,23,24],[27,28],[28,29]]
# keymap-drawer does not infer US-layout shifted characters from &kp or hold-taps.
# Display them explicitly, while retaining the actual tap and hold bindings.
shifted={'Sym':{0:'{',1:'}',10:'<',11:'>',12:'?',13:':',14:'|',
                21:'"',22:'_',23:'+',24:'~'},
         'Num':{1:'&',2:'*',3:'(',11:'$',12:'%',13:'^',14:'+',
                22:'!',23:'@',24:'#',33:')'}}
for layer, keys in shifted.items():
 for pos, symbol in keys.items():
  key=data['layers'][layer][pos]
  data['layers'][layer][pos]={**(key if isinstance(key,dict) else {'t':key}),'s':symbol}
# The parser exposes macro names rather than their user-visible shifted action.
for pos in range(27,31): data['layers']['Media'][pos]['s']='Clear'
data['layers']['Media'][15]={'t':'Output','s':'USB'}
data['layout']={'qmk_info_json':'draw/totem-layout.json'}
for layer in ['Button','Nav','Mouse','Media','Num','Sym','Fun']:
 data['layers'][layer][32]={'t':'Magic','h':'Shift','s':'Caps Word','type':'trans'}
held={'Nav':(33,'Nav'), 'Mouse':(34,'Mouse'), 'Num':(36,'Num'), 'Sym':(35,'Sym'), 'Fun':(37,'Fun')}
for layer,(pos,name) in held.items(): data['layers'][layer][pos]={'t':name,'type':'held'}
(root/'draw/keymap.yaml').write_text(yaml.safe_dump(data,sort_keys=False,allow_unicode=True))
config=yaml.safe_load((root/'draw/config.yaml').read_text())
def render(name,layers,columns=2,show_combos=False,separate_combos=False):
 payload=copy.deepcopy(data); payload['layers']={k:payload['layers'][k] for k in layers}
 if not show_combos: payload['combos']=[]
 opts=copy.deepcopy(config);opts['draw_config']['n_columns']=columns
 if show_combos and separate_combos:
  opts['draw_config']['separate_combo_diagrams']=True
  opts['draw_config']['svg_extra_style'] += '\nrect.held { fill: #d6dce1; fill-opacity: 0.7; stroke: #9da9b2; stroke-width: 1.5; }'
 elif show_combos:
  opts['draw_config']['combo_w']=38; opts['draw_config']['combo_h']=23
  # Move the three-key fence below the overlapping C+V marker.
  payload['combos'][5].update({'a':'bottom','o':0.05,'s':-0.55,'d':True,'w':50})
 buffer=StringIO(); KeymapDrawer(config=Config(**opts),out=buffer,**payload).print_board()
 doc=ET.fromstring(buffer.getvalue());ns='{http://www.w3.org/2000/svg}'
 for node in doc.iter(ns+'text'):
  classes=node.get('class','').split(); size=19 if 'label' in classes else 12 if 'footer' in classes else 10 if any(x in classes for x in ['hold','shifted']) else 14
  for span in node.iter(ns+'tspan'):
   m=re.search(r'font-size:\s*([\d.]+)%',span.get('style',''))
   if m: span.set('style',f'font-size: {size*float(m[1])/100:.2f}px')
 doc.insert(0,ET.Element(ns+'rect',{'width':'100%','height':'100%','fill':'#f4f6fa'}))
 svg=ET.tostring(doc,encoding='unicode');(root/f'draw/{name}.svg').write_text(svg)
 cairosvg.svg2png(bytestring=svg.encode(),write_to=str(root/f'draw/{name}.png'),scale=2)
render('miryoku-base',['Base'],1)
render('miryoku-num',['Num'],1)
render('miryoku-combos',['Base'],1,True,True)
render('miryoku-combo-overlay',['Base'],1,True)
render('miryoku-nav-mouse',['Nav','Mouse'])
render('miryoku-essential',['Base','Num','Sym','Nav'])
render('miryoku-layers',['Base','Tap','Nav','Mouse','Num','Sym','Fun','Media','Button','Unused'])
print('Rendered 38-key Miryoku diagrams from the ZMK source.')
