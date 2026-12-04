# Totem 13+13 G/H trial

This is a custom QWERTY-familiar, Colemak-inspired alphabet on a Miryoku-inspired 38-key Totem. It uses exactly 13 letter positions per hand: four straight finger columns and one extra index-finger key on each home row. The inner top and bottom index positions are disabled on **every** layer. The two far-pinky Hyper and Meh keys remain available as optional exceptions.

```text
Left:                         Right:
 Q   W   F   D   ·             ·   L   U   Y   K
 A   R   S   T   G             H   N   E   I   O
 Z   X   C   V   ·             ·   M   J   P   B
```

Compared with the previous 13+13 Colemak-DH trial, D, P, H, M, V and B change positions; the other 20 letters stay put. Z/X/C/V and G/H/M match their logical QWERTY positions. V and the left Cmd hold are both on the left index finger, so use right-hand N/Cmd for Cmd+V, or use Paste on Nav. The home-row holds are **Ctrl, Option, Shift, Command** from the outside towards the centre, mirrored across the hands. Select the **U.S. or ABC** macOS input source: the keyboard sends the new letters itself.

## Thumbs and Magic Shift

| Left, outside to inside | Tap | Hold |
| --- | --- | --- |
| Outer | One-shot Shift | Shift |
| Middle | Backspace | Nav |
| Inner | Tab | Mouse |

| Right, inside to outside | Tap | Hold |
| --- | --- | --- |
| Inner | Enter | Sym |
| Middle | Space | Num |
| Outer | Escape | Fun |

The left outer key replaces Escape/Media; Escape remains on the right outer thumb. Tap Magic Shift to shift the next key, even immediately after typing a letter. Double-tap to start Caps Word; tapping while Shift is active also starts it. Caps Word continues over letters and ends on Space and many punctuation keys. Hold the key for ordinary Shift. One-shot Shift expires after 900 ms. These are initial timings and need a physical trial.

Magic Shift is transparent through the active layers, so you can hold it and the Sym thumb together. The right middle thumb sends Backspace while Nav is held, as in the previous configuration. The left and right far-pinky keys send Hyper (Cmd+Ctrl+Option+Shift) and Meh (Ctrl+Option+Shift), useful for Homerow.

## Symbol layer

Hold the **right inner Enter/Sym thumb**. The left-hand keys below are shown in their physical positions; shifted characters are shown after a slash. Shift can come from the Magic Shift thumb or an available Shift modifier.

```text
 [ / {    ] / }    (        )       ·
 , / <    . / >    / / ?    ; / :   \ / |
 ' / "    - / _    = / +    ` / ~   ·
```

The parentheses are sent as shifted US number keycodes; applying Shift again does not turn them into angle brackets. For `<` and `>`, use Shift with comma and period. For `?`, use Shift with slash. On the right half, Sym also has `! @ # $` across the usable top row, `%` on the inner home key, and `^ & * +` across the usable bottom row; the right home modifiers remain available. These right-hand symbols take the same hand as the Sym thumb, so test whether they are comfortable.

## Base-layer punctuation combos

Press the listed keys together within 50 ms. The combos apply only on Base;
Sym and the other layers retain their normal bindings.

| Keys | Result |
| --- | --- |
| W+F | comma |
| F+D | full stop |
| L+U | question mark |
| U+Y | backslash |
| C+V | backtick |
| X+C+V | fenced-block trigger |
| M+J | single quote |
| J+P | double quote |

L+U uses a 75 ms prior-idle guard because `lu` is a common letter sequence:
if another non-modifier key was pressed less than 75 ms before the chord, it
will type letters instead. A brief pause after the preceding key may be needed
before using `?`. The guard reduces some accidental triggers; it cannot prevent
all of them, such as an overlapping L/U roll after a longer pause. The other
combos have no prior-idle guard. Try ordinary prose and shortcuts as well as
deliberate chords, and adjust the timing if either misses or misfires occur.

The fence types `;;fence` and **does not send Enter**; expansion requires the
imported `raycast-code-fence.json` snippet in Raycast. Test in an unsent field,
including terminal agents, because applications can interpret snippet
expansion differently. The fence is also on Fun + the left inner home index
key. Backtick is also on Sym + the left bottom index key and Nav + the left top
middle-finger key. For macOS Cmd+backtick, hold right N/Cmd and press C+V.
Cmd+C and Cmd+V can be typed separately; rolling C and V together within the
chord window can instead trigger the backtick shortcut.

## Num, navigation, mouse and controls

Hold **right middle Space/Num** for a left-hand number pad. Its top, home and bottom rows contain 7–9, 4–6 and 1–3 on the three inner straight columns. The pinky column is `+`, `-`, `/` from top to bottom. The left middle thumb sends `0`, and the inner thumb sends decimal point. Those four operator/decimal keys produce the same characters even if Shift is held. Num is hold-to-use; its former lock controls have been removed.

The number keys are ordinary US number-row keys, so holding Shift produces the
usual symbols: `1 !`, `2 @`, `3 #`, `4 $`, `5 %`, `6 ^`, `7 &`, `8 *`,
`9 (` and `0 )`. For example, hold **Space/Num** with the right thumb, hold
**Shift** on the right middle home key (the E position), then tap **2** with
the left middle finger. The left outer Magic Shift thumb also remains available
through Num. The shifted characters assume the macOS U.S. or ABC input source.

Hold **left middle Backspace/Nav** for the inverted-T arrows on the right. On the left hand, Page Up is the top index column and Page Down is the inner home index key. On Mouse, scroll Up/Down occupy those same positions. Nav and Mouse keep Paste, Copy, Cut and Undo on the right bottom straight columns, with Redo on the right inner home key. Nav line start/end send Cmd+Left/Right. On Mouse the right thumbs perform right, left and middle click.

Hold **right outer Escape/Fun** for F1–F12 on the left in a numpad-like arrangement. On the right, the index top key is Volume Up, the index bottom key is Volume Down, and the inner index home key is Mute. The right bottom ring key is `Base 2×`, retained as an exit if Fun was locked from Media. For Bluetooth settings: while holding Fun, double-tap the right bottom pinky key (`Lock Media 2×`), then release Fun. On Media, the right bottom straight columns select Bluetooth profiles 0, 1, 2 and 3, from index to pinky; **Shift plus a profile clears its pairing**. The right inner home key toggles USB/Bluetooth output. Double-tap the left top index key (`Base 2×`) to leave Media. Confirm this route in a safe scratch session before relying on it to switch Macs.

### What “2×”, “Lock” and Button mean

`2×` means tap a control twice in quick succession. `Lock` makes a layer stay
active after the thumb key is released; `Base 2×` exits a locked layer and
returns to the normal alphabet. `Boot 2×` enters the firmware bootloader.
`Tap 2×` switches to a plain-letter layer without the usual layer-hold thumb
keys; it can require resetting the keyboard to return to Base. These controls
remain on some layers, but the requested Nav and Num controls were removed.

The **Button** layer is activated by holding the left bottom pinky **Z** key.
It offers clipboard commands, modifiers and mouse clicks on the thumbs; some
overlap with Nav and Mouse. Tap Z normally to type Z.

## Diagrams and builds

- Essential layers: [PNG](draw/miryoku-essential.png) · [SVG](draw/miryoku-essential.svg)
- [Base layout](draw/miryoku-base.png)
- [Number layer with shifted symbols](draw/miryoku-num.png)
- [Punctuation combos](draw/miryoku-combos.png)
- [Base with light combo overlays](draw/miryoku-combo-overlay.png)
- [All layers](draw/miryoku-layers.png)
- [Nav and Mouse together](draw/miryoku-nav-mouse.png)
- [Research notes and standard-Colemak comparison](docs/13-key-layout-research.md)
- [Build and flash instructions](README.md#build-and-flash-the-totem)
- [HUD setup and refresh](hud/README.md)

The configuration uses pinned ZMK and Zephyr and the HUD module. The custom fence code is in this repository. The root GitHub Actions workflow builds the root configuration after it is pushed; the firmware artifacts are not themselves committed. The previous local Colemak-DH UF2 remains available for rollback. See [VALIDATION.md](VALIDATION.md) for what was actually tested. Firmware simulation does not prove physical comfort, timing or Raycast behavior.
