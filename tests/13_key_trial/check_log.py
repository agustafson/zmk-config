#!/usr/bin/env python3
"""Check user-visible HID output and the system-layer route in a simulator log."""
from pathlib import Path
import re
import sys

log = Path(sys.argv[1]).read_text()
presses = [(int(code, 16), int(implicit, 16)) for code, implicit in re.findall(
    r'hid_listener_keycode_pressed: usage_page 0x07 keycode 0x([0-9A-Fa-f]+) implicit_mods 0x([0-9A-Fa-f]+)', log)]
# K M J P B H V D, Backspace, Space, comma, slash, held Shift+slash, right
# parenthesis, PgUp/PgDn/Up, F followed by one-shot Shift A then R,
# another one-shot Shift A then R, double-tap Caps Word A/R, Space,
# B after Media is exited, Cmd+V, Cmd+[ on Sym, sequential F D, then comma,
# period, question mark, backslash, backtick, the literal ;;fence trigger,
# single quote, double quote, P/L/U typed through the L+U guard, sequential
# Cmd+C and Cmd+V, Cmd+backtick, the physical L/U keys on Sym, a fence with
# X pressed last, and the X/Option hold with Y.
# There must be no Enter keycode.
expected = [(0x0e,0),(0x10,0),(0x0d,0),(0x13,0),(0x05,0),(0x0b,0),(0x19,0),(0x07,0),(0x2a,0),(0x2c,0),
            (0x36,0),(0x38,0),(0xe1,0),(0x38,0),(0x27,2),(0x4b,0),(0x4e,0),
            (0x52,0),(0x09,0),(0xe1,0),(0x04,0),(0x15,0),
            (0xe1,0),(0x04,0),(0x15,0),
            (0xe1,0),(0x04,2),(0x15,2),(0x2c,0),(0x05,0),
            (0xe3,0),(0x19,0),(0xe3,0),(0x2f,0),(0x09,0),(0x07,0),
            (0x36,0),(0x37,0),(0x38,2),(0x31,0),(0x35,0),
            (0x33,0),(0x33,0),(0x09,0),(0x08,0),(0x11,0),(0x06,0),(0x08,0),
            (0x34,0),(0x34,2),(0x13,0),(0x0f,0),(0x18,0),
            (0xe3,0),(0x06,0),(0x19,0),(0xe3,0),(0x35,0),
            (0x1e,2),(0x1f,2),
            (0x33,0),(0x33,0),(0x09,0),(0x08,0),(0x11,0),(0x06,0),(0x08,0),
            (0xe6,0),(0x1c,0)]
assert presses == expected, f'unexpected keyboard presses: {presses}'
assert re.search(r'layer_changed: layer 9 state 1.*?layer_changed: layer 6 state 1.*?layer_changed: layer 6 state 0.*?layer_changed: layer 0 state 1', log, re.S)
assert 'caps_word_keycode_state_changed_listener: Deactivating caps_word' in log
assert re.search(r'pressed: usage_page 0x07 keycode 0xE3.*?pressed: usage_page 0x07 keycode 0x19.*?released: usage_page 0x07 keycode 0xE3', log, re.S)
assert re.search(r'pressed: usage_page 0x07 keycode 0xE3.*?pressed: usage_page 0x07 keycode 0x2F.*?released: usage_page 0x07 keycode 0xE3', log, re.S)
# One-shot Shift is released after A and before R; the held Shift around slash
# is registered before slash and released before the next symbol.
assert re.search(r'keycode 0x04 implicit_mods 0x00.*?hid_listener_keycode_released: usage_page 0x07 keycode 0xE1.*?hid_listener_keycode_pressed: usage_page 0x07 keycode 0x15 implicit_mods 0x00', log, re.S)
print('PASS: 13+13 symbols, navigation, Magic Shift and Media return')
