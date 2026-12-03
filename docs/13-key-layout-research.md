# Totem: 13 letter positions per hand

## J, B and keeping J/K/L together

The proposed G/H-balanced layout below puts J on the right middle bottom key
and B on the right pinky bottom key. This is not because J is frequent: in the
saved prose-heavy letter-pair proxy J accounts for approximately 0.16% of
letters and B for 1.38%. The placement was selected while minimizing just
distinct-letter same-finger pairs within the limited five-slot search described
below. In particular, the right middle finger already types E and U, so putting
B there makes BE/EB and BU/UB same-finger; examples include *be*, *because*,
*but* and *build*. It is a trade-off against B/O on the right pinky in the
balanced draft, not evidence that J needs a premium key.

```text
G/H balanced:                     Swap J and B:
Q W F D ·   · L U Y K            Q W F D ·   · L U Y K
A R S T G   H N E I O            A R S T G   H N E I O
Z X C V ·   · M J P B            Z X C V ·   · M B P J

J/K adjacent on bottom:           J/K/L/P on top:
Q W F D ·   · L U Y P            Q W F D ·   · J K L P
A R S T G   H N E I O            A R S T G   H N E I O
Z X C V ·   · M B J K            Z X C V ·   · M U B Y
```

For the last option, the bottom-right M/U/B/Y assignment is the best of all
six permutations of U/B/Y by the same narrow model, with M kept in its
QWERTY position and all other shown letters fixed. Other arrangements, including
changing the right home row, were not searched.

| Candidate | 90/10 distinct-letter same-finger pairs | Salient shared-finger pairs |
| --- | ---: | --- |
| G/H balanced | 1.769% | B/O, P/I |
| Swap J and B | 2.293% | B/E, B/U |
| J/K adjacent on bottom | 2.529% | B/E, B/U, O/P |
| J/K/L/P on top | 3.612% | I/L, E/K, O/P |

These numbers use the same 90%-English, 10%-code letter-pair snapshot as the
other comparisons. They are not accuracy, speed, comfort or pain measurements;
they exclude non-letter keys, rolls, same-finger skipgrams and other effects.
For J/K/L/P on top, the J, K and L keys keep their QWERTY *fingers* but move
one row. With the existing right home row, K/E share the middle finger and
L/I share the ring finger; the latter affects common IL/LI transitions.
Preserving order and preserving finger assignment are useful but different
forms of familiarity, neither of which guarantees fast adaptation between
row-staggered and column-staggered keyboards. Do not treat these limited
checks as exhaustive optimization.

Reproduce the table with `python3 docs/layout-study/compare_familiar.py`.
No alphabet change has been applied to the firmware.

## QWERTY-familiar G/H alternatives

The user asked for a more QWERTY-familiar 13+13 option: keep G and H on the
inner home keys, and retain familiar positions wherever practical. Three
proposals keep **Q, W, A, G, H, Z, X, C, V and M** in their corresponding
QWERTY positions. They are research candidates; the active firmware remains
the Colemak-DH-derived 13+13 layout.

```text
Balanced:                         QWERTY P:
Q W F D ·   · L U Y K            Q W F D ·   · L U Y P
A R S T G   H N E I O            A R S T G   H N E I O
Z X C V ·   · M J P B            Z X C V ·   · M J B K

Keep P in current DH position:
Q W F P ·   · L U Y K
A R S T G   H N E I O
Z X C V ·   · M J B D
```

The **balanced** version moves six letters relative to the current 13+13 DH
trial. It gives up P's current location but avoids assigning P to the same
pinky as O. The QWERTY-P option retains one more familiar position, but P and O
share the right pinky, including common `OP`/`PO` sequences. The third changes
only four letter positions from the current trial, but D and O share that pinky
(`DO`/`OD`). The balanced version also has trade-offs: B/O share the pinky,
P/I share the ring finger, and H/N/M share the right index. The two extra home
positions are occupied by G and H, so P cannot also occupy an inner home key.

In QWERTY on the comparable matrix, B's original location is the excluded
left inner bottom position, so it cannot stay exactly there under the user's
no-diagonal rule. P's original position is the **right top pinky**, not an
inner index key. The QWERTY familiarity counts use logical matrix positions;
the row-staggered MacBook and column-staggered Totem do not have identical
physical geometry. They exclude punctuation and do not quantify transfer of
finger motion or muscle memory.

| Candidate | Exact QWERTY letter positions | Positions changed from 13+13 DH | Same-finger distinct-letter pairs, 90/10 proxy |
| --- | ---: | ---: | ---: |
| Current 13+13 DH | 7 | 0 | 1.760% |
| Balanced G/H | 10 | 6 | 1.769% |
| QWERTY P | 11 | 6 | 2.015% |
| Keep DH P | 10 | 4 | 1.983% |

The 90/10 metric combines independently normalized English and code letter
pair datasets, as documented below; it omits punctuation, shifts, shortcuts,
skipgrams, rolls, errors, ergonomics and actual speed. It is not an estimate
of pain or a user study. The balanced candidate was the best same-finger score
among the 120 permutations of P/D/J/K/B in five chosen positions with all
other letters held fixed; it was not optimized over all 26-letter layouts or
evaluated on held-out typing. Reproduce the displayed comparison with
`python3 docs/layout-study/compare_familiar.py` from the repository root.

## Standard Colemak versus Colemak-DH, adapted to 13+13

Both of these are **custom adaptations**, not the published layouts. The dots
are the inner top/bottom positions that the user wants to avoid; the two inner
home positions remain in use.

```text
Standard Colemak-derived               Colemak-DH-derived
Q W F P ·   · L U Y K                Q W F P ·   · L U Y K
A R S T D   H N E I O                A R S T G   M N E I O
Z X C V ·   · M J B G                Z X C D ·   · H J B V
```

The standard-derived version retains the QWERTY positions of Z, X, C and V,
making their physical locations familiar. It puts D and H on the inner home
keys. The DH version keeps the current DH locations of G, M, D and H, so it is
closer to what the user has already been practising. Both require relocating
letters that would otherwise occupy excluded positions; the same position for
an individual letter does not guarantee the same effort for a modifier shortcut.
For example, on standard-derived, left Cmd on T and V are both on the index
finger, so use the right-hand Cmd with V.

In the saved 90% prose / 10% code letter-bigram model, the provisional
standard-derived layout gives 1.815% distinct-letter same-finger pairs versus
1.760% for the DH-derived layout. This tiny model-specific difference does not
predict typing speed, error rate, comfort or strain. The standard-derived
version makes GO/OG a same-pinky sequence, while the DH-derived version makes
BI/IB a same-ring sequence; both deserve a physical trial. D and H together
account for approximately 8.3% of the model's letter frequency on the two
inner home positions. These are usage estimates, not measurements or limits.

The standard Colemak design explicitly values QWERTY familiarity; Colemak-DH
changes some positions to address index reaches. Removing the diagonal positions
does not make those tradeoffs disappear: our two designs relocate different
letters, and the inner-home index keys are still used. Sources: [Colemak
design](https://colemak.com/Design), [Colemak-DH](https://colemakmods.github.io/mod-dh/).

Research notes, 3 December 2026. These began as proposals; the 13+13 Colemak-DH adaptation was subsequently built as the root trial, as described in [MIRYOKU.md](../MIRYOKU.md). The standard-Colemak adaptation and other candidates remain research, not additional active firmware. The geometry uses four three-key finger columns per hand, plus one additional index-finger position on each home row. The unused inner top and bottom positions are shown as dots. All 26 positions are letters, so punctuation needs another access path. The two inner home keys still require a horizontal reach.

## Punctuation combo ideas for a later trial

For the DH adaptation only, these are possible **two-finger chord ideas**, not implemented:

| Chord | Possible output | Shifted output |
| --- | --- | --- |
| W+F | comma | `<` |
| F+P | full stop | `>` |
| X+C | apostrophe | double quote |
| C+D | slash | question mark |
| H+J | backslash | pipe |

This is physically symmetric in that each chord uses adjacent fingers; test whether each hand and position is comfortable. It deliberately uses bottom-row keys within the straight columns, since the user clarified those are fine. `F+P` currently produces backtick, and `W+F+P` currently produces the fence. Reassigning those positions requires deliberately resolving the overlapping pairs and triple and retesting fence behavior; it would also change an established shortcut. X currently doubles as Option when held, so X+C needs particular testing with modifier holds and the existing combo recognition. Backtick remains accessible on Sym and Nav, and the fence remains on Fun, but adding any proposed combos is a separate decision.

The saved English bigram snapshot estimates WF/FW, FP/PF, XC/CX, CD/DC and HJ/JH at approximately 0.0036%, 0.0038%, 0.021%, 0.0081% and 0.0002% respectively of adjacent letter pairs. Those are corpus frequencies, **not accidental-trigger rates**: they omit spaces, punctuation, hold duration, rolls, typing speed and interactions with other chords. A combo delays or intercepts its constituent keys while the keyboard decides whether a chord is forming. Check ordinary typing, shortcuts, overlapping three-key chords and false positives on the actual device before expanding the set.

## Correction: straight index reaches

The user clarified that the difficult movement is the **diagonal reach to the inner top and bottom keys**. They did not say straight up/down index reaches are difficult. The earlier analysis incorrectly asserted that they were difficult and added an extra penalty for them. That assertion is withdrawn. Straight index-column positions remain allowed on every layer, and the diagonal inner top/bottom positions remain excluded.

The search script now defaults to `standard`, which removes the extra index-top/bottom penalty while retaining the same general non-home-row penalty applied to all fingers. That general penalty is still a modelling assumption, not a statement from the user. The separate `historical-index-penalty` mode reproduces earlier work for comparison. The other assumptions, including the ring-finger cap and moderate inner-home use, are still provisional.

A 90%-prose rerun without the extra penalty produced this **exploratory** candidate, with E on the left middle finger:

```text
J M U P ·   · K X Q F
I N E C W   D T R A S
Y H Z G ·   · B L O V
```

In the same in-sample letter-bigram model, its 90/10 same-finger rate was 0.685%, compared with 0.814% for the earlier 90/10 draft. This is not a controlled test of comfort, speed or generalization, nor proof of an optimal layout. The model still omits skipgrams, real punctuation and modifiers, rolls, familiarity and actual biomechanics. A different seed or scoring weights may produce a different arrangement.

The corrected understanding strengthens the case for trying the Colemak-DH adaptation: retaining D and H directly below the index home keys is not itself contrary to the user's stated preference. No firmware or live keymap changed.

Reproduce the corrected and historical searches:

```sh
node docs/layout-study/optimize.mjs prose 20261203 standard
node docs/layout-study/optimize.mjs prose 20261203 historical-index-penalty
```

## Notes for independent review

The latest 90%-prose draft places **E on the right ring finger**, alongside U and Z, and S on the right pinky. Under the 90/10 letter-pair frequency proxy, the right ring accounts for about 16.1% of letters and the right pinky about 8.6%; E itself contributes about 12.5%. The older 50/50 draft places E on the left middle finger. These are model estimates of letter activity, not measures of force, actual usage or injury risk. The model did not enforce the user's subsequently stated preference for putting E on a middle finger.

The Colemak-DH-derived candidate keeps D and H below the index fingers and P and L above them. In the 90/10 letter-frequency proxy, these four positions total approximately 15.0% of letter use, including about 8.3% for D and H below the home row. The prose draft assigns K, B, X and J to its four top/bottom index positions, totalling approximately 2.8%. These figures exclude punctuation and are based on bigram marginals, not direct measurements of physical effort. The user clarified that straight vertical index reaches are acceptable, so those frequencies should not be interpreted as evidence of discomfort.

The original Colemak-DH adaptation A was chosen using Norvig's web bigrams, before the preference for prose over code was established. I checked all 24 ways to place the same four displaced letters B, V, J and K in the four unused right-hand letter slots, while holding the other 22 letter positions fixed. One provisional alternative is:

```text
Q W F P ·   · L U Y K
A R S T G   M N E I O
Z X C D ·   · H J B V
```

The first adaptation scored 1.845% for English and 1.961% for the 90/10 mix on the saved distinct-key same-finger-letter-pair metric; this alternative scored 1.632% and 1.760% respectively. This deliberately narrow search did not compare rolls, skips, comfort, symbol/Shift layers, actual use or retained letter positions beyond the fixed 22. It may create new same-finger sequences, such as `BI` and `IB`. Its pinky placements need a real physical trial. No one should choose a layout on this score alone.

The unconstrained search applies a ring-finger limit of 17%, an inner-key range of 4-8%, effort weights chosen for the task, and a weak balance penalty. These are provisional parameters, not measured safety thresholds. Because it models letter bigrams and estimated letter frequency only, it cannot evaluate same-finger skipgrams, trigrams, roll direction, repeated-key strain, realistic symbol entry, one-shot Shift, home-row modifier timing, shortcut ergonomics or long-term comfort. It was selected on the data used to score it and was not evaluated on held-out user-like text. The [Graphite author](https://github.com/rdavison/graphite-layout) gives a concrete example of punctuation and Shift interactions that a letter-focused optimizer can miss.

The next validation should compare existing Colemak-DH, both Colemak adaptations, and any new draft with a held-out corpus and physical tests. Collect only text the user is happy to share or analyze locally, and never use a keylogger to collect passwords or private input. Compare common words and trigrams, same-finger transitions, per-finger loads, layer use and errors over time; vary the assumptions rather than trusting one score.

## Re-evaluation: prose is dominant

On 3 December 2026 the user clarified that writing code should be downweighted substantially. As an explicit starting assumption, the `prose` run weights English letter pairs at 90%, Go at 5%, TypeScript at 2.5%, and JavaScript at 2.5%. The weights apply after each corpus is normalized over adjacent ASCII letter pairs. This does not mean 10% of all keystrokes are code, and it does not count punctuation, spaces, Shift, layer use or real editing behavior. The same 26 positions, effort assumptions and finger-load constraints are used as in the balanced analysis below.

The seeded 90/10 search yielded:

```text
P Q L K ·   · X M U F
C A R T D   Y I N E S
G O W B ·   · J H Z V
```

| Layout | English same-finger pairs | Go | TypeScript | JavaScript | 90/10 letter-pair mix |
| --- | ---: | ---: | ---: | ---: | ---: |
| Previous 50/50 searched draft D | 0.918% | 1.373% | 1.372% | 1.386% | 0.964% |
| New 90/10 searched draft | 0.703% | 1.998% | 1.627% | 1.659% | 0.814% |

The new draft is better on the model's English same-finger measure and worse on all three code corpora. This is a useful clue, not a user study or a speed, accuracy or injury-risk prediction; both were selected using these same datasets and the search also optimizes its other assumed effort costs. It does not account for trigrams, rolls, same-key repetitions, symbol layers, modifiers, shortcuts, or actual hand biomechanics. The candidate has not been tried on the Totem.

The new and old drafts have 20 of their 26 letters in different physical positions. That does not prove the prose weighting alone requires 20 moves: hand symmetry, multiple near-equivalent layouts, the seeded stochastic search and its arbitrary effort assumptions also influence the result. Indeed, a 95%-prose run produced a different-looking map with the exact same sets of letters assigned to fingers and the same same-finger-bigram results, but assigned those groups to different fingers/hands. A 100%-prose run found another candidate with different tradeoffs. Multiple seeds at 90% also produced different maps with near-identical scores. A held-out prose corpus, alternate effort weights, learning costs and physical tests are needed before choosing a winner.

All commands run from the repository root:

```sh
node docs/layout-study/optimize.mjs prose 20261203 historical-index-penalty       # historical 90/10
node docs/layout-study/optimize.mjs prose-95 20261203 historical-index-penalty    # historical 95/5
node docs/layout-study/optimize.mjs prose-only 20261203 historical-index-penalty  # historical 100% prose
node docs/layout-study/optimize.mjs balanced 20261203 historical-index-penalty    # historical 50/50
node docs/layout-study/optimize.mjs prose 101 historical-index-penalty            # historical alternate seed
```

The saved [letter-pair snapshot](layout-study/letter-bigrams.tsv) and [search script](layout-study/optimize.mjs) contain the inputs and algorithm. No firmware, existing keymap, or live layer mapping changed during this analysis. The earlier results below remain useful as a documented 50/50 comparison, not the current recommended weighting.

## Existing work and sources

- [Engram 2021](https://github.com/binarybottle/engram-2021) explicitly starts with 24 positions in eight finger columns, with two additional letters elsewhere. It is a close precedent, but does not place one extra letter on each inner home position. The author has since developed Engram-en. No established layout using this exact 13+13 arrangement was verified in the search; that does not mean none exists.
- [Colemak-DH](https://colemakmods.github.io/mod-dh/) addresses uncomfortable index reaches, and its matrix layout is the relevant basis for the Totem. It still uses inner top and bottom positions. [Gallium](https://github.com/GalileoBlues/Gallium) has different column- and row-staggered variants; the author notes pinky/ring usage and corpus sensitivity. [Graphite](https://github.com/rdavison/graphite-layout) is closely related to Gallium and was generated with an English corpus; its author describes limits involving punctuation layers and Shift.
- [Canary](https://github.com/Apsu/Canary) is another previously discussed layout, but the published arrangement needs changes for this 13+13 geometry. It was not adapted or benchmarked in this first pass, so no ranking is asserted.
- [Norvig's Mayzner analysis of Google Books](https://www.norvig.com/mayzner.html) supplied data cited in Engram's published design. The separate [Google Web-derived bigram table](https://norvig.com/ngrams/count_2l.txt) and its [documentation](https://www.norvig.com/ngrams/) provide a convenient public dataset for the preliminary calculation below. They are different datasets; do not conflate them.
- [Granite English n-grams](https://github.com/fohrloop/granite-english-ngrams) publishes a documented 40% Leipzig and 60% Reddit mix. Its companion [code n-grams](https://github.com/fohrloop/granite-code-ngrams) publishes a 40% Python, 20% TypeScript, 20% JavaScript, 10% Rust and 10% CSS mix. There is no Go in that stated mix; add a separately collected Go corpus for this user's workflow. Source code alone is not a log of keystrokes: autocomplete, generated text, paired delimiters and editing commands change what is typed.
- [Keyboard Layout Optimizer](https://github.com/dariogoetz/keyboard_layout_optimizer) supports multilayer analysis and custom geometry; [Kühlmak](https://github.com/fxkuehl/kuehlmak) can generate n-grams from a supplied text file. Verify the geometry, finger mapping and layer model before using either for comparisons. Keep private or work code local and use only permitted data.

## Four starting candidates

These are custom drafts, not standard published layouts. Each has 13 letters per hand, with each letter used once. Slots are left-to-right; the middle-row inner keys are the fifth left and first right keys. Their punctuation, shortcuts and layers are not yet designed. For A-C, the moved letters were assigned using an initial same-finger-bigram exercise, not an optimization of comfort. Candidate D is a separate exploratory search.

### A. Colemak-DH-derived

```text
Q W F P ·   · L U Y B
A R S T G   M N E I O
Z X C D ·   · H K J V
```

Four letters move from the current layout: B and V cross to the right; J and K leave the right inner top/bottom positions. The home row and other 22 letters stay on their current physical keys. F+P and W+F+P remain available in their existing physical positions, subject to testing the full layer design. More pinky use and same-finger sequences may be the price of preserving the other letters.

### B. Graphite-derived

```text
B L D W ·   · F O U J
N R T S G   Y H A E I
Q X M C ·   · P V Z K
```

Z, V and K leave excluded inner positions and fill the right bottom row. Graphite's home rows remain intact. This requires substantially more relearning and needs a fresh shortcut and punctuation design.

### C. Gallium-derived

```text
B L D C ·   · Y O U J
N R T S G   P H A E I
X Q M W ·   · F V Z K
```

Based on the Gallium variant previously discussed, with excluded inner-column letters V, Z, J and K relocated to the available right-hand positions. Gallium and Graphite are related, but this draft has its own tradeoffs and is not a standard Gallium variant.

### D. Freely searched draft

```text
Y V I K ·   · X H Q G
U S E T D   L R N A C
W F J B ·   · Z M O P
```

This draft comes from an exploratory search on the actual 26 letter positions, rather than preserving an existing layout. Its 50/50 prose/code mix gives 50% to Granite English, 25% to Go and 12.5% each to TypeScript and JavaScript. The Go sample covers 3,507 `.go` files in the local Go 1.27.4 distribution source, including its compiler/toolchain and standard library; tests, vendor, testdata and conventionally marked generated files were excluded. The sample includes comments and formatting. It is not a recording of the user's typing. The Granite project publishes separate [English](https://github.com/fohrloop/granite-english-ngrams) and [code](https://github.com/fohrloop/granite-code-ngrams) statistics; their respective source revisions were `ac28c7f6c6d996d5ed83cf5f827dbf1c787cd348` and `257d5ccc3e20a64b5b826b3b6148ad860eb37832`.

The [letter-pair snapshot](layout-study/letter-bigrams.tsv) and [search script](layout-study/optimize.mjs) make this historical result repeatable with `node docs/layout-study/optimize.mjs balanced 20261203 historical-index-penalty` from the repository root. Each dataset is normalized over its ASCII letter pairs before weighting; upper and lower case are combined. Counts include repeated-letter pairs in the denominator, while repeats on the same key are excluded from the same-finger numerator.

The historical objective adds same-finger bigram frequency, a provisional penalty of 0.016 per non-home-row letter, 0.020 per inner-home letter, 0.025 per pinky letter, and 0.035 extra per index top/bottom letter (now withdrawn), weighted by the letter frequencies estimated from the two-letter marginals. It also adds `0.10 * (left-hand share - 0.5)^2`. These coefficients are subjective design assumptions, not measured physical costs. As a provisional interpretation of moderate inner-key use, the search constrains each inner key to at least 1% of the estimated letter frequency and the two combined to 4-8%. It also caps each ring finger at 17% of estimated letter use; this cap is an arbitrary screening assumption, not a clinical limit. A seeded simulated-annealing search ran 70 restarts of 30,000 proposed swaps. It does not establish a global optimum.

| Layout | English | Go distribution | TypeScript | JavaScript | 50/50 mix |
| --- | ---: | ---: | ---: | ---: | ---: |
| Current Colemak-DH | 1.126% | 2.534% | 2.460% | 2.636% | 1.834% |
| Candidate A | 1.845% | 3.018% | 2.996% | 2.979% | 2.424% |
| Candidate B | 1.843% | 3.602% | 2.818% | 3.096% | 2.561% |
| Candidate C | 1.846% | 3.644% | 2.824% | 3.056% | 2.569% |
| Candidate D | 0.918% | 1.373% | 1.372% | 1.386% | 1.147% |

The search estimates Candidate D's left-to-right finger loads as 6.3%, 8.9%, 20.1%, 14.0%, 12.5%, 13.9%, 16.0%, and 8.3%; the high left-middle load deserves a physical trial. The two center keys together account for approximately 7.8% of estimated letter use. The table is **only same-finger distinct-letter pair frequency**, with different fingers assigned to the eight vertical columns and inner home keys assigned to their adjacent index finger. The mix is 50% English plus a code half that is 50% Go, 25% TypeScript and 25% JavaScript. The ratios do not estimate real typing speed, pain or accuracy. This model does not account for rolls, trigrams, repeats, Shift, punctuation layers, autocomplete, command shortcuts or real typing errors. Candidate D was selected on these datasets, so the apparent advantage is not independent validation. Compare against held-out text, different weights, and physical use before making any decision.

## Small, reproducible English-bigram comparison

I evaluated each candidate and the current Colemak-DH layout against all 676 entries in [Norvig's two-letter count table](https://norvig.com/ngrams/count_2l.txt). Each of eight finger columns is assigned to one finger; its inner home key, or all three inner keys in the current layout, belongs to the index. A same-finger bigram here is a pair of *different letters* assigned to the same finger. Percentages divide the weighted count of those pairs by the sum of all 676 counts, including repeated-letter pairs in the denominator. No punctuation, thumb, modifier, code, cross-hand latency, comfort or speed is modelled.

| Layout | Same-finger distinct-letter pairs | Interpretation |
| --- | ---: | --- |
| Current Colemak-DH, including inner top/bottom keys | 2.535% | Baseline; includes the stretches the user dislikes. |
| Candidate A | 2.871% | Preserves 22 physical letter positions but increases the modelled SFB rate. |
| Candidate B | 2.924% | One Graphite-inspired arrangement, not Graphite's published score. |
| Candidate C | 2.928% | One Gallium-inspired arrangement, not Gallium's published score. |

These are corpus-specific model outputs, not typing speed, accuracy, pain predictions or a meaningful proof that one draft is best. In candidate A, for example, the extra bottom-row assignment makes `KE`, `BO` and `OV` same-finger sequences. In candidate B, `AV`, `OV` and `VA` become same-finger sequences. For the three derived drafts, I searched only the permutations of the displaced letters while leaving the other positions fixed, not the space of all possible layouts. In A, the best SFB arrangement is tied if B and V swap between the top and bottom right pinky positions; the choice of B on top is provisional.

To reproduce from a downloaded copy of the count file, use `python3 - count_2l.txt` and the following script. It accepts the source's tab-separated pair/count lines, checks all 676 pairs and verifies that each candidate contains every letter once.

```python
from pathlib import Path
import sys

counts = {}
for line in Path(sys.argv[1]).read_text().splitlines():
    pair, count = line.split()
    counts[pair.upper()] = int(count)
assert len(counts) == 676

# Columns correspond to left pinky through right pinky; index groups include inner keys.
layouts = {
    'current': ['QAZ', 'WRX', 'FSC', 'PTDGBV', 'JMKLNH', 'UE', 'YI', 'O'],
    'colemak draft': ['QAZ', 'WRX', 'FSC', 'PTDG', 'LNHM', 'UEK', 'YIJ', 'OBV'],
    'graphite draft': ['BNQ', 'LRX', 'DTM', 'WSCG', 'FHPY', 'OAV', 'UEZ', 'JIK'],
    'gallium draft': ['BNX', 'LRQ', 'DTM', 'CSWG', 'YHFP', 'OAV', 'UEZ', 'IJK'],
}
total = sum(counts.values())
for name, columns in layouts.items():
    fingers = {letter: i for i, group in enumerate(columns) for letter in group}
    assert sorted(''.join(columns)) == list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    sfb = sum(n for pair, n in counts.items()
              if pair[0] != pair[1] and fingers[pair[0]] == fingers[pair[1]])
    print(f'{name}: {100 * sfb / total:.3f}%')
```

## Thumb and testing questions

The user confirmed that the unused thumb is the left outer Escape/Media key, and prefers the Urob-style Magic Shift. The no-diagonal constraint applies to all layers. Hyper and Meh on the far-pinky keys remain optional exceptions. Retain Bluetooth profile selection on a system or Fun layer; put volume up, down and mute on Fun if possible. Prioritize frequently used symbols under the hand opposite the symbol thumb, with a separate number pad. A prior [urob-inspired configuration](../alternatives/urob/README.md) includes a Magic Shift: hold Shift; tap shortly after a letter to repeat it or otherwise use one-shot Shift; double-tap or Shift+tap for Caps Word, with timing conditions. It is not in the active firmware. A simpler Shift/one-shot key is another option. Reassigning Escape/Media also means finding a deliberate route to Media and Bluetooth settings.

Compare the candidates on the actual Totem with representative prose and occasional code; track difficult reaches, errors, fatigue, symbol use, layer switching and home-row mod reliability. The built trial and rollback details are in [MIRYOKU.md](../MIRYOKU.md).
