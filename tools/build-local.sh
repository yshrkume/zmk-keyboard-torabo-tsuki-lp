#!/bin/sh
set -eu

# hhkb-mac: build the right-trackball pair only. Never flash or alter host settings.
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
IMAGE='zmkfirmware/zmk-build-arm@sha256:edb1c953438c6f720ddb79c3762f3972013b7fbbaf4fff3592fc869983e7afc5'
DRY_RUN=0
if [ "${1:-}" = '--dry-run' ]; then DRY_RUN=1; shift; fi
if [ "$#" -ne 1 ] || [ "$1" != right ]; then
    printf 'Usage: %s [--dry-run] right\nOnly hhkb-mac (right Central + left Peripheral) is maintained.\n' "$0" >&2
    exit 2
fi
printf 'Profile: hhkb-mac\nSource: %s/config/keymap.keymap\nDependencies: %s/config/west.yml (pinned commits)\nOutput: %s/artifacts/local-build\nNo flashing; releases/ is never overwritten.\n' "$ROOT" "$ROOT" "$ROOT"
if [ "$DRY_RUN" -eq 1 ]; then exit 0; fi

mkdir -p "$ROOT/.build-workspace" "$ROOT/artifacts/local-build"
docker run --rm -i \
    --mount "type=bind,source=$ROOT,target=/repo,readonly" \
    --mount "type=bind,source=$ROOT/.build-workspace,target=/workspace" \
    --mount "type=bind,source=$ROOT/artifacts/local-build,target=/artifacts" \
    --workdir /workspace "$IMAGE" sh -s <<'CONTAINER_SCRIPT'
set -eu
TMPDIR=$(mktemp -d /workspace/build-output.XXXXXX)
trap 'rm -rf "$TMPDIR"' EXIT
mkdir -p /workspace/config
# Refuse to reset locally edited dependencies during synchronization.
if [ -f /workspace/.west/config ]; then
    west forall -c 'test -z "$(git status --porcelain)"'
fi
cp /repo/config/west.yml /workspace/config/west.yml
if [ ! -f /workspace/.west/config ]; then west init -l /workspace/config; fi
# Branches such as main/v0.3 are not used: every revision in west.yml is a SHA.
west update --fetch-opt=--filter=tree:0
west zephyr-export
west manifest --freeze --active-only > "$TMPDIR/dependencies-frozen.yml"
cmp /repo/config/west.yml "$TMPDIR/dependencies-frozen.yml"

build_half() {
    SHIELD=$1
    SNIPPETS=$2
    NAME=$3
    west build -p -s /workspace/zmk/app -d "/workspace/build/managed-$NAME" \
        -b bmp_boost -S "$SNIPPETS" -- \
        "-DSHIELD=$SHIELD" -DZMK_CONFIG=/repo/config \
        -DKEYMAP_FILE=/repo/config/keymap.keymap -DZMK_EXTRA_MODULES=/repo
    cp "/workspace/build/managed-$NAME/zephyr/zmk.uf2" "$TMPDIR/$NAME.uf2"
    cp "/workspace/build/managed-$NAME/zephyr/zephyr.dts" "$TMPDIR/$NAME.dts"
    cp "/workspace/build/managed-$NAME/zephyr/.config" "$TMPDIR/$NAME.config"
}
build_half torabo_tsuki_lp_right 'studio-rpc-usb-uart;split-central;input-trackball;input-listener' torabo_tsuki_lp_right_central
build_half torabo_tsuki_lp_left studio-rpc-usb-uart torabo_tsuki_lp_left_peripheral
cp /repo/config/keymap.keymap "$TMPDIR/keymap.keymap"
(cd "$TMPDIR" && sha256sum keymap.keymap > keymap-source.sha256)
cp "$TMPDIR/"* /artifacts/
# Portable relative filenames; do not reference ephemeral container paths.
(cd /artifacts && sha256sum ./*.uf2 keymap.keymap dependencies-frozen.yml > SHA256SUMS)
printf '%s\n' 'BUILT, NOT FLASHED. Compare with the previous firmware identified in README before adopting.' > /artifacts/build-status.txt
CONTAINER_SCRIPT
