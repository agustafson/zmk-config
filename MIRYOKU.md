# Totem 13+13 Colemak-DH trial

This is a custom Colemak-DH adaptation on a Miryoku-inspired 38-key Totem. It uses exactly 13 letter positions per hand: four straight finger columns and one extra index-finger key on each home row. The inner top and bottom index positions are disabled on **every** layer. The two far-pinky Hyper and Meh keys remain available as optional exceptions.

```text
Left:                         Right:
 Q   W   F   P   ·             ·   L   U   Y   K
 A   R   S   T   G             M   N   E   I   O
 Z   X   C   D   ·             ·   H   J   B   V
```

Compared with your previous Totem Colemak-DH layout, B and V move to the right, and J and K fill the right-hand straight columns. The other 22 letters retain their physical positions. The home-row holds are **Ctrl, Option, Shift, Command** from the outside towards the centre, mirrored across the hands. Select the **U.S. or ABC** macOS input source: the keyboard sends the new letters itself.

## Thumbs and Magic Shift

| Left, outside to inside | Tap | Hold |
| --- | --- | --- |
| Outer | Magic: repeat a recent letter, otherwise one-shot Shift | Shift |
| Middle | Backspace | Nav |
| Inner | Tab | Mouse |

| Right, inside to outside | Tap | Hold |
| --- | --- | --- |
| Inner | Enter | Sym |
| Middle | Space | Num |
| Outer | Escape | Fun |

The left outer key replaces Escape/Media; Escape remains on the right outer thumb. Magic Shift follows the earlier urob-inspired behavior: a tap within 1,200 ms of an unmodified letter repeats it; otherwise it makes the next key shifted. After a pause or nonletter, double-tap to start Caps Word; tapping while Shift is active also starts it. Immediately after a letter, the repeat rule can take precedence, so do not assume every double-tap starts Caps Word. Caps Word continues over letters and ends on Space and many punctuation keys. Hold the key for ordinary Shift. One-shot Shift expires after 900 ms. These are initial timings and need a physical trial. A tap shortly after a letter repeats the letter, so use a hold for immediate capitalization if that is not what you want.

Magic Shift is transparent through the active layers, so you can hold it and the Sym thumb together. The right middle thumb sends Backspace while Nav is held, as in the previous configuration. The left and right far-pinky keys send Hyper (Cmd+Ctrl+Option+Shift) and Meh (Ctrl+Option+Shift), useful for Homerow.

## Symbol layer

Hold the **right inner Enter/Sym thumb**. The left-hand keys below are shown in their physical positions; shifted characters are shown after a slash. Shift can come from the Magic Shift thumb or an available Shift modifier.

```text
 [ / {    ] / }    (        )       ·
 , / <    . / >    / / ?    ; / :   \ / |
 ' / "    - / _    = / +    ` / ~   ·
```

The parentheses are sent as shifted US number keycodes; applying Shift again does not turn them into angle brackets. For `<` and `>`, use Shift with comma and period. For `?`, use Shift with slash. On the right half, Sym also has `! @ # $` across the usable top row, `%` on the inner home key, and `^ & * +` across the usable bottom row; the right home modifiers remain available. These right-hand symbols take the same hand as the Sym thumb, so test whether they are comfortable.

F+P on Base still sends backtick, and W+F+P sends the existing Raycast fence trigger. Both use a 50 ms chord window. The fence types `;;fence` and **does not send Enter**; expansion requires the imported `raycast-code-fence.json` snippet in Raycast. Test in an unsent field, including terminal agents, because applications can interpret snippet expansion differently. The fence is also on Fun + the left inner home index key. A plain backtick is also on Sym + the left bottom index key and Nav + the left top middle-finger key.

Additional punctuation combos are **ideas for a later trial**, not active: possible top-row W+F for comma and F+P for period would replace the current F+P backtick chord, and the overlapping W+F+P fence must be evaluated as a group. Letter-pair collisions, rolling across chords, Shift and timing all need testing; avoid promising accidental-trigger-free typing.

## Num, navigation, mouse and controls

Hold **right middle Space/Num** for a left-hand number pad. Its top, home and bottom rows contain 7–9, 4–6 and 1–3 on the three inner straight columns. Tap the left middle thumb for 0, left inner thumb for minus, and left home pinky for decimal point. Num lock is accessed by holding Nav and double-tapping the left bottom middle-finger key (`Lock Num 2×`). Exit a locked Num layer with its `Base 2×` key on the right top index column. This is a manual layer lock, not automatic Num Word.

Hold **left middle Backspace/Nav** for the inverted-T arrows on the right. On the left hand, Page Up is the top index column and Page Down is the inner home index key. On Mouse, scroll Up/Down occupy those same positions. Nav and Mouse keep Paste, Copy, Cut and Undo on the right bottom straight columns, with Redo on the right inner home key. Nav line start/end send Cmd+Left/Right. On Mouse the right thumbs perform right, left and middle click.

Hold **right outer Escape/Fun** for F1–F12 on the left in a numpad-like arrangement. Right bottom index, middle and ring keys are Volume Down, Mute and Volume Up. For rarely used Bluetooth settings: while holding Fun, double-tap the right bottom pinky key (`Lock Media 2×`), then release Fun. On Media, the right bottom straight columns select Bluetooth profiles 0, 1, 2 and 3, from index to pinky; **Shift plus a profile clears its pairing**. The right inner home key toggles USB/Bluetooth output. Double-tap the left top index key (`Base 2×`) to leave Media. Confirm this route in a safe scratch session before relying on it to switch Macs.

## Diagrams and builds

- [Base layout](draw/miryoku-base.png)
- [All layers](draw/miryoku-layers.png)
- [Nav and Mouse together](draw/miryoku-nav-mouse.png)
- [Research notes and standard-Colemak comparison](docs/13-key-layout-research.md)
- [Build and flash instructions](README.md#build-and-flash-the-totem)
- [HUD setup and refresh](hud/README.md)

The configuration uses pinned ZMK and Zephyr, the HUD module, and the pinned urob `zmk-adaptive-key` module. The custom fence code is in this repository. The root GitHub Actions workflow builds the root configuration after it is pushed; the firmware artifacts are not themselves committed. The previous local Colemak-DH UF2 remains available for rollback. See [VALIDATION.md](VALIDATION.md) for what was actually tested. Firmware simulation does not prove physical comfort, timing or Raycast behavior.
