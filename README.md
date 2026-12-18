# torabo-tsuki LP(M) — `hhkb-mac` firmware

My ZMK keymap and firmware for the [torabo-tsuki LP(M)](https://github.com/sekigon-gonnoc/torabo-tsuki-lp), a split keyboard with a trackball on the right half. The layout follows an HHKB-style arrangement for macOS. I use it every day. Every change is built and checked before I flash it, and every version I keep gets a release record.

**Current release: [v1.8](releases/hhkb-mac-v1.8/) (2026-10-07).** The right half has v1.8. The left half keeps its earlier released image.

![v1.8 base layer](docs/keymap/torabo-tsuki-lp-m-v1.8-base.svg)

## How changes are managed

- **Releases don't change.** Each adopted version gets its own folder under [`releases/`](releases/). It holds the UF2 images, the keymap source, the frozen dependency list, `SHA256SUMS`, and a `release.json`. The JSON records what was tested on the device and what was not.
- **Builds are reproducible.** [`tools/build-local.sh`](tools/build-local.sh) builds inside a Docker image pinned by digest. Every west dependency is pinned to a commit SHA. The script stops if a dependency has local edits, and it never flashes anything. A rebuild of the v1.2 source matched the released right-half UF2 byte for byte.
- **Diagrams come from the source.** [`tools/render-keymap-diagrams.py`](tools/render-keymap-diagrams.py) draws the SVG layer sheets from the keymap. It stops if the keymap's hash differs from the one I last reviewed, so a diagram can't silently drift from the firmware.
- **There is always a way back.** Old releases are never deleted or overwritten.
- **Git is the only source of truth.** The `.keymap` in [`config/`](config/) is the only place I edit. ZMK Studio is for trying things out, and anything I keep goes back into the source.

## Layers (v1.8)

| # | Layer | How to reach it | What it does |
|---|---|---|---|
| 0 | Base | — | HHKB-style letters. A dedicated Hyper key (Ctrl+Option+Cmd) sits right of the left Space for window management. A Voice key sends F13 for push-to-talk dictation. |
| 1 | Mouse | Mouse key | The ball scrolls, at 1/20 speed vertically and 1/2 horizontally. F, D and S give left, right and middle click. |
| 2 | NumNav | Right Fn | Numbers and symbols. H, J, K and L are arrow keys. |
| 3 | Function | Right Fn, then the bottom-left key | Z and X switch output between USB and Bluetooth. A, S and D select Bluetooth profiles 0, 1 and 2. |
| 4 | RMouse | Hold L for 200 ms | J is left click (hold it and move the ball to drag or select text). K is right click. |
| 5 | Scroll | Hold L, then hold H | The ball scrolls. |

Layer sheets: [Base](docs/keymap/torabo-tsuki-lp-m-v1.8-base.svg) · [Mouse](docs/keymap/torabo-tsuki-lp-m-v1.8-mouse.svg) · [Fn](docs/keymap/torabo-tsuki-lp-m-v1.8-fn.svg) · [Function](docs/keymap/torabo-tsuki-lp-m-v1.8-function.svg) · [RMouse](docs/keymap/torabo-tsuki-lp-m-v1.8-rmouse.svg) · [Scroll](docs/keymap/torabo-tsuki-lp-m-v1.8-scroll.svg)

## Build

You need Docker and Git. Set `REPO` to the absolute path of your clone.

```sh
REPO='/absolute/path/to/zmk-keyboard-torabo-tsuki-lp'
/bin/sh "$REPO/tools/build-local.sh" --dry-run right  # preview
/bin/sh "$REPO/tools/build-local.sh" right            # build
```

Output goes to `artifacts/local-build/`. The GitHub Actions workflow runs only when started by hand (`workflow_dispatch`), so pushing a commit does not start a build.

## Flash and roll back

Put the half you are flashing into its bootloader, then copy that half's UF2 onto the volume that appears. To get back to a known-good state, flash the UF2 from a release folder, not a fresh build. The left half always runs a released image. If the keyboard connects but typing doesn't reach the Mac, the wrong Bluetooth profile is probably selected. Hold right Fn, then hold the bottom-left key, then press A to select profile 0.

## Files

| Path | What it holds |
|---|---|
| [`config/keymap.keymap`](config/keymap.keymap) | The keymap I edit |
| [`config/west.yml`](config/west.yml) | Pinned dependency SHAs |
| [`releases/`](releases/) | Snapshots of every adopted version |
| [`boards/`](boards/), [`snippets/`](snippets/), [`src/`](src/) | Shield and input-device definitions from the maker |
| [`docs/operations-log.ja.md`](docs/operations-log.ja.md) | My detailed change log, in Japanese |
| [`docs/voice-setup.md`](docs/voice-setup.md) | Voice key and dictation setup, in Japanese |

## Credits and license

Based on [sekigon-gonnoc/zmk-keyboard-torabo-tsuki-lp](https://github.com/sekigon-gonnoc/zmk-keyboard-torabo-tsuki-lp), and the maker's commit history is kept. Licensed under the GPL-3.0, as described in [LICENSE](LICENSE).
