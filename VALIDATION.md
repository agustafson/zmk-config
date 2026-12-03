# Validation

## Nav, Num and Fun cleanup

- Nav no longer has its former double-tap controls or bottom-row Option. Page Up/Down and Shift+arrow selection remain in their previous positions. Num's right hand keeps only its home modifiers, apart from the previously retained far-pinky Meh key and the Num thumb.
- Fun puts Volume Up on the right index top, Mute on the right inner home key, and Volume Down on the right index bottom. Base 2× moves to the right bottom ring position so locked Fun still has an exit; the Media layer remains available.
- Diagrams and HUD definitions were regenerated and validated. The GitHub Actions native-simulator fixtures cover the emptied keys, Nav paging and Shift+arrow, the volume controls, the Media → Fun → Base exit, and the Num pad. Refer to the Actions run for the firmware build and test result; physical testing remains necessary.

## Revised Num pad, 4 December 2026

- The Num layer places `+`, `-`, `/` on the pinky column and `.` on the left inner thumb. These four behaviors mask a held Shift while sending their requested symbol; the digits retain ordinary number-row Shift behavior.
- The generated Num and all-layer diagrams and HUD definitions were checked against the keymap. `tests/num_pad` exercises the operators with and without Shift, `2` and Shift+`2`, and both Shift locations in the GitHub Actions `numpad-test` job. Refer to the Actions run for its result; the updated firmware still needs a physical keyboard trial.

## Shifted number labels, 4 December 2026

- The active Num bindings use ZMK's standard `N0`–`N9` keyboard usages; the right E-position is Shift and the left Magic Shift falls through to Base. Under a US/ABC host input source those usages have the standard shifted number-row symbols.
- Regenerated the layer drawing and HUD definitions, and validated all ten number/symbol labels against the parsed keymap. No keyboard firmware changed. This was a source and diagram check; the Num+Shift sequence has not yet been tested on the physical keyboard or in a new simulator run.

## G/H punctuation combos, 4 December 2026

- The left XIAO nRF52840 firmware compiled with the eight Base-only chords and is saved locally as `totem_left_13key_gh_combos.uf2`. The right UF2 rebuilt byte-for-byte identical to the previous G/H right UF2; no right-hand flash is needed for this change. The prior `totem_left_13key_gh_familiar.uf2` is retained locally as a rollback. UF2 files are ignored by Git.
- The native-simulator scenario checked every chord, including C+V backtick, X+C+V fence with X pressed both first and last, and all punctuation. It checked that the fence types `;;fence` without Enter, that sequential Cmd+C/Cmd+V and Cmd+backtick work, that X still holds Option, and that the physical L/U keys retain their Sym bindings. A fast P/L/U sequence demonstrated the 75 ms L+U prior-idle guard, and a deliberate L+U chord after a pause produced `?`. The guard cannot prevent all false activations, especially an L/U roll after a longer pause; it can also require a pause when deliberately typing `?`.
- All layer diagrams and two combo diagrams were rebuilt with light, partly transparent combo styling; the HUD importer accepted 38 keys, ten layers and eight combos. The new firmware, typing timing and HUD have not yet been tried on the physical keyboard.

## QWERTY-familiar G/H trial, 3 December 2026

- Left and right XIAO nRF52840 firmware built with pinned ZMK, Zephyr and HUD. The new right firmware is byte-for-byte identical to a rebuild of the previous DH source with the same settings. It differs by eight bytes from the older saved right UF2; existing compatible right firmware should still work, but the new right UF2 is available if needed. The left G/H and prior 13+13 DH UF2s are saved locally and ignored by Git.
- The native-simulator scenario passed for the relocated letters, Space/Backspace, Magic Shift, punctuation, Nav, Media access, Cmd+V using right-hand Cmd, Cmd+[ on Sym, and the preserved physical backtick/fence chords (now F+D and W+F+D). Sequential F then D outside the 50 ms chord window produced both letters. The fence sent `;;fence` without Enter. The simulation cannot prove that a fast overlapping F/D roll will never accidentally trigger the chord, or verify physical comfort, Bluetooth pairing, Raycast expansion or app behavior.
- All ten layer diagrams were regenerated, including the Tap and unreachable Unused layers; the HUD importer accepted 38 keys and ten layers. Neither the new firmware nor refreshed HUD has yet been tested on the physical keyboard.

## Magic Shift without repeat, 3 December 2026

- The revised left-half firmware built with the pinned ZMK, Zephyr and HUD sources, without the adaptive-key dependency. It is saved locally as `totem_left_13key_colemak_dh_no_repeat.uf2`; the prior 13+13 firmware and the earlier swapped-thumb firmware remain available as rollbacks. The right half and layer positions are unchanged.
- The native-simulator scenario and keycode-log check passed: tap Magic immediately after F and the next A is shifted, without repeating F; one-shot Shift also works after idle, held Shift works on Sym, and double-tap Caps Word works immediately after a letter. The existing Nav, Sym, backtick, fence and Fun → Media → Base checks also passed. A simulator cannot determine physical comfort or timing; the new firmware has not yet been tested on the physical keyboard.

## 13+13 Colemak-DH trial, 3 December 2026

- The left and right XIAO nRF52840 firmware compiled with the pinned ZMK, Zephyr, HUD and adaptive-key sources. The right UF2's SHA-256 matches `totem_right_colemak_only.uf2` byte for byte. The left trial is saved as `totem_left_13key_colemak_dh.uf2`; the previous swapped-thumb firmware is retained as a rollback. Firmware files are ignored by Git.
- One ZMK native-simulator scenario checked the relocated right-hand letters, Backspace and Space, Sym comma/slash/Shift+slash/right parenthesis, Nav Page Up/Down/Up, Magic Shift repeat, one-shot Shift and double-tap Caps Word, the Fun → Media → Base route, and the existing backtick and fence chords. The keycode snapshot and an independent log check passed; the fence trigger contained no Enter. The test does not verify actual Bluetooth pairing, Raycast expansion, subjective comfort or physical timing.
- keymap-drawer produced and checked 38-key diagrams; the four forbidden inner diagonal positions are blank on every layer. The HUD importer accepted the drawing as 38 keys and ten layers with the existing two combos. The layer-only transport remains enabled. Physical keyboard and HUD use of this new build have not yet been tested.
- This changes the default source, but has not been pushed or checked by GitHub Actions. A push triggers the repository workflow, which builds the root configuration. The GitHub workflow result is not implied by the local builds.

## Colemak-DH restored with swapped thumbs, 21 November 2026

- The left-half firmware built using the pinned ZMK and HUD sources. The previous right-half builds for Colemak-DH and QWERTY have identical hashes, so this keymap change needs only the left half flashed if the prior right firmware is installed.
- All 16 ZMK simulator scenarios passed, including both thumb taps, the Nav and Num holds, F+P backtick, right-hand Cmd plus F+P, W+F+P fence trigger, sequential F/P typing, punctuation, navigation and clipboard actions. The simulator does not establish physical timing or Raycast expansion.
- The 38-key diagrams and layer HUD data were regenerated and validated. This firmware and HUD update have not yet been tested on the physical keyboard.

## Space and Backspace swap, 20 November 2026

- The left-half firmware rebuilt successfully. Simulator checks passed for the new Backspace and Space taps, Num and Nav holds, and the Sym-layer right parenthesis. The right-half firmware from the preceding QWERTY build remains byte-for-byte identical to the previous right build.
- Base and Tap diagrams and the HUD data were regenerated and validated. The new firmware has not yet been tested on the physical keyboard. Nav retains its existing Backspace editing key on the right middle thumb while Nav is active.

## QWERTY trial, 20 November 2026

- Both XIAO nRF52840 Totem halves compiled with the pinned ZMK and HUD sources. The QWERTY right-hand UF2 is byte-for-byte identical to the previous right build; the left must be flashed to change the layout. The previous Colemak-DH left UF2 is retained locally as a rollback.
- Fourteen ZMK native simulator scenarios passed, including C+V backtick, right-hand Cmd plus C+V, X+C+V emitting the Raycast trigger without Enter, overlapping E and R typing as letters, Sym apostrophe, Backspace, punctuation, navigation and clipboard actions. Simulation cannot establish physical chord comfort or timing, or test Raycast expansion.
- The 38-key diagrams were regenerated and validated; the HUD importer accepted ten layers and the two combos. The QWERTY firmware and updated HUD have not yet been tested together on the physical keyboard.

## Previous Colemak-DH validation

Validated locally on 16 November 2026 against Miryoku ZMK source `559aa4beae75cb3206ab411b7da2adb9665c6896`, ZMK `4dd95d7840eb3d5a3f59bb29fbf1ab054715ef85` and Zephyr `10ba6d0cb38bc3d258775d27982f707599320085`.

- Both wireless XIAO nRF52840 Totem halves compiled and linked locally.
- After reorganizing this repository, both halves were built again with the configuration copied to a separate directory, matching the important file-placement behavior of the planned GitHub workflow. The workflow itself has not yet run on GitHub.
- Nine ZMK keyboard simulator scenarios passed with the customized Inverted-T layout: F+P backtick, Cmd+backtick, W+F+P typing `;;fence` with no Enter, thumb Backspace, Nav Page Up, Page Down, Up, Mac Undo and Mac Copy. A separate simulation of the new Mouse Up position produced negative vertical pointer movement. The click check was run before the Inverted-T change; the current mouse position mappings are also checked by `draw/validate.py`.
- keymap-drawer parsed 38 positions for each layer; `draw/validate.py` checks the visual alignment, selected Mac clipboard bindings, Backspace and replaced keys.

## Layer-only HUD integration

- Both halves built locally against HUD module v1.2.0 (`ddf52fb44a29fd7de2b260a465604c016b934458`) and the existing pinned ZMK and Zephyr sources. The left build enables the USB and Bluetooth signal transports; its generated devicetree sets `positions` to false. The right UF2 matches the previous right build byte for byte.
- The nine existing ZMK simulator scenarios passed with the HUD module included. The HUD module's standalone firmware tests passed 45 checks. The host test suite ran 590 tests with 22 skipped; it was isolated from the user's home directory. A targeted check verified that `Feed(keys=False, sessions=False)` creates neither the HID key reader nor a session store, drops key and position messages, and still passes layer messages.
- The HUD imported the generated drawing with 38 keys and ten layers; the configured IDs 0 through 9 matched the Miryoku layer list. The pinned Mac-panel patch was checked against a clean copy of v1.2.0.
- The user subsequently confirmed the HUD displayed the keyboard's layers. The newly rebuilt firmware and updated drawing have not yet been tested together on the physical keyboard. The dependency was reviewed only for the integration and layer-only data path, not comprehensively audited for security.

## QWERTY removal and punctuation

- Both halves rebuilt successfully. The right-hand UF2 is byte-for-byte unchanged; the left-hand firmware must be reflashed to remove QWERTY.
- Twelve simulator scenarios passed, including checks that the old QWERTY shortcut no longer changes the alphabet, Shift plus slash emits `?`, and Sym plus the Space thumb emits `)`. These cover firmware behavior, not the user's macOS input source or physical timing.
- The compiled keymap contains no `Extra` layer or Extra activation behavior. Its unreachable `Unused` placeholder preserves the other HUD layer IDs. The regenerated HUD data includes shifted punctuation and retains the same IDs.

The user confirmed Seeed Studio XIAO BLE/nRF52840 controllers. Not verified: the actual purchased Totem+ matrix, pin wiring, bootloader, physical keycaps, Bluetooth pairing, macOS pointer feel, timing, Homerow, Raycast snippet expansion, or GitHub Actions. The mouse-up and click log checks were inspected manually; the keyboard HID regression scenarios are preserved in `tests/`. Simulation cannot prove physical comfort or reliability.
