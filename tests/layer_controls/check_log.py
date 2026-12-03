#!/usr/bin/env python3
"""Check navigation, volume and a safe exit from the locked Fun layer."""
from pathlib import Path
import re
import sys

log = Path(sys.argv[1]).read_text()
pressed = [(int(page, 16), int(key, 16)) for page, key in re.findall(
    r'hid_listener_keycode_pressed: usage_page 0x([0-9A-Fa-f]+) keycode 0x([0-9A-Fa-f]+)', log)]
# Empty keys must not send anything. Up and Down are ordinary arrows; Fun's
# three controls emit consumer volume-up, mute, volume-down; final B proves
# the Fun -> Media -> locked Fun -> Base path can be exited.
expected = [(0x07,0x52),(0x07,0x51),(0x07,0x4b),(0x07,0x4e),
            (0x07,0xe1),(0x07,0x52),(0x07,0x51),(0x07,0x50),
            (0x0c,0xe9),(0x0c,0xe2),(0x0c,0xea),(0x07,0x05)]
if pressed != expected:
    raise AssertionError(f'Unexpected (usage page, keycode): {pressed!r}')
assert re.search(r'layer_changed: layer 9 state 1.*?layer_changed: layer 6 state 1.*?'
                 r'layer_changed: layer 9 state 1.*?layer_changed: layer 0 state 1', log, re.S)
arrow_reports = []
lines = log.splitlines()
for index, line in enumerate(lines):
    match = re.search(r'hid_listener_keycode_pressed: usage_page 0x07 keycode 0x(50|51|52)', line)
    if not match:
        continue
    for following in lines[index+1:index+12]:
        mods = re.search(r'zmk_hid_implicit_modifiers_press: Modifiers set to 0x([0-9A-Fa-f]+)', following)
        if mods:
            arrow_reports.append((int(match.group(1), 16), int(mods.group(1), 16)))
            break
    else:
        raise AssertionError('Arrow had no modifier report')
assert arrow_reports == [(0x52,0),(0x51,0),(0x52,2),(0x51,2),(0x50,2)], arrow_reports
print('PASS: Nav cleanup, Fun volume controls and return to Base')
