# Simulator regression scenarios

`13_key_trial` exercises the current 13+13 trial, including its symbols, Nav, Magic Shift and Media layer route. `num_pad` checks Num operators, empty right-hand rows and effective Shift state; `layer_controls` checks Nav cleanup, unchanged paging and Shift+arrow selection, volume controls and the route back from locked Fun. Both run automatically in GitHub Actions. Other fixtures describe the earlier five-column Miryoku layout and are kept as historical regression examples; several deliberately no longer match the current mapping. The tests use ZMK native_sim and cannot verify the physical keyboard or host applications.

Create a separate west workspace using a copy of this repository's `config/` directory; do not initialize west at this repo root because its `zephyr/` folder is the fence module. After `west init -l config`, `west update` and `west zephyr-export`, run from that workspace's `zmk/app`, with this repository as an extra module:

```sh
ZMK_EXTRA_MODULES=/path/to/totem-miryoku-zmk ./run-test.sh /path/to/totem-miryoku-zmk/tests/13_key_trial
```

The workspace's `config/west.yml` must contain the pinned HUD dependency. To check the system-layer sequence as well as the keycode snapshot, run `python3 /path/to/totem-miryoku-zmk/tests/13_key_trial/check_log.py /path/to/full-simulator.log`. The simulator fixture is one scenario, not a complete proof of all timing combinations.
