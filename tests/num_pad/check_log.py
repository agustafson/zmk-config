#!/usr/bin/env python3
"""Check effective HID modifiers for the actual Num keymap in native_sim."""
from pathlib import Path
import re
import sys

lines = Path(sys.argv[1]).read_text().splitlines()
actual = []
for index, line in enumerate(lines):
    match = re.search(r'hid_listener_keycode_pressed: usage_page 0x07 keycode 0x([0-9A-Fa-f]+)', line)
    if not match:
        continue
    keycode = int(match.group(1), 16)
    if keycode >= 0xe0:  # physical Shift events, not emitted characters
        continue
    for following in lines[index + 1:index + 12]:
        effective = re.search(r'zmk_hid_implicit_modifiers_press: Modifiers set to 0x([0-9A-Fa-f]+)', following)
        if effective:
            actual.append((keycode, int(effective.group(1), 16)))
            break
    else:
        raise AssertionError(f'No effective modifier report after {line}')

# US HID: plus is Shift+equals, while minus, slash and dot have no Shift.
# The second 2 is shifted while the right Shift is held; the third uses the
# left Magic Shift, after a mod-morph operator has restored that modifier.
expected = [(0x2e, 2), (0x2d, 0), (0x38, 0), (0x37, 0), (0x1f, 0),
            (0x2e, 2), (0x2d, 0), (0x38, 0), (0x37, 0), (0x1f, 2),
            (0x2d, 0), (0x1f, 2)]
if actual != expected:
    raise AssertionError(f'Unexpected (keycode, effective modifiers): {actual!r}')
print('PASS: Num operators, shifted 2, and both Shift keys')
