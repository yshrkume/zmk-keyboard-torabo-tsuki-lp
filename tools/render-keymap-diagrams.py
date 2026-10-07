#!/usr/bin/env python3
"""Generate exact SVG keymap reference sheets; never access a device.

SVG sources and a machine-readable manifest are written beneath --output-dir.
Rasterize the SVGs with a local SVG renderer for Obsidian PNG attachments.
"""
import argparse
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEYMAP = ROOT / 'config/keymap.keymap'
SHIELD = ROOT / 'boards/shields/torabo_tsuki_lp'
PROFILE = 'hhkb-mac-v1.8'
# Update this only after reviewing the source, sheet instructions, and labels.
EXPECTED_KEYMAP_SHA256 = '40bd55f85381b85883485fa583ee65401a094118c874bc1f0d0edf00287d58b0'
HYPER_BINDING = ('&kp', 'LC(LA(LGUI))')
# Official M PCB: right-trackball cutout removes SW68/SW67 (M47/M48, L61/L62).
# Layout data still has 52 entries; this physical reference has 50 switches.
BALL_POSITIONS = {47, 48}
W, H = 1800, 1100
FONT = '"Arial Unicode MS", "Hiragino Sans", sans-serif'
INK, MUTED = '#193047', '#536A7E'
COLORS = {'base': '#245A88', 'fn': '#B26B07', 'mouse': '#087F79', 'function': '#7040A0', 'rmouse': '#087F79', 'scroll': '#087F79'}


def parse_sources():
    source = KEYMAP.read_text()
    layers = []
    for n in range(6):
        block = re.search(r'layer_' + str(n) + r'\s*\{(.*?)\n\s*\};', source, re.S).group(1)
        raw = re.search(r'bindings\s*=\s*<(.*?)>;', block, re.S).group(1)
        bindings = [tuple(x.split()) for x in re.findall(r'&[^&]+', raw)]
        assert len(bindings) == 66, (n, len(bindings))
        layers.append(bindings)
    transforms = (SHIELD / 'torabo_tsuki_lp.dtsi').read_text()
    def rc(size):
        part = re.search(r'size_' + size + r'_transform:.*?map\s*=\s*<(.*?)>;', transforms, re.S).group(1)
        return re.findall(r'RC\((\d+),(\d+)\)', part)
    lmap, mmap = rc('l'), rc('m')
    positions = [lmap.index(p) for p in mmap]
    assert positions == list(range(12, 30)) + list(range(32, 66))
    physical = (SHIELD / 'torabo_tsuki_lp_layouts.dtsi').read_text().split('physical_layout_m:')[1].split('physical_layout_l:')[0]
    geometry = [list(map(int, re.findall(r'-?\d+', line))) for line in re.findall(r'<&key_physical_attrs\s+([^>]+)>', physical)]
    assert len(geometry) == len(positions) == 52
    assert all(len(g) == 7 for g in geometry)
    return source, layers, positions, geometry


NAMES = {'TAB': 'Tab', 'BSPC': 'Bksp', 'LCTRL': 'Ctrl', 'LSHFT': 'Shift', 'RSHFT': 'Shift',
         'LALT': 'Alt', 'RALT': 'RAlt', 'LGUI': 'Cmd', 'RGUI': 'RCmd', 'SPACE': 'Space',
         'LC(LA(LGUI))': 'Hyper', 'F13': 'Voice',
         'RET': 'Enter', 'ESC': 'Esc', 'SEMI': ';', 'SQT': "'", 'COMMA': ',', 'DOT': '.',
         'FSLH': '/', 'BSLH': '\\', 'LBKT': '[', 'RBKT': ']', 'GRAVE': '`', 'MINUS': '-',
         'EQUAL': '=', 'LEFT': '←', 'DOWN': '↓', 'UP': '↑', 'RIGHT': '→',
         'HOME': 'Home', 'END': 'End', 'PG_UP': 'PgUp', 'PG_DN': 'PgDn', 'DEL': 'Del'}
SHIFT = {'N1': '!', 'N2': '@', 'N3': '#', 'N4': '$', 'N5': '%', 'N6': '^', 'N7': '&',
         'N8': '*', 'N9': '(', 'N0': ')', 'GRAVE': '~', 'MINUS': '_', 'EQUAL': '+',
         'SEMI': ':', 'SQT': '"', 'COMMA': '<', 'DOT': '>', 'FSLH': '?', 'LBKT': '{', 'RBKT': '}', 'BSLH': '|'}


def label(b):
    if b == ('&lt', '4', 'L'): return 'L'
    if b[0] == '&kp':
        k = b[1]
        return k[1:] if re.fullmatch('N[0-9]', k) else NAMES.get(k, k)
    if b[0] == '&mo': return {'1': 'Mouse', '2': 'Fn', '3': 'F層', '5': 'Scroll'}[b[1]]
    if b[0] == '&mkp': return {'LCLK': '左Click', 'RCLK': '右Click', 'MCLK': '中Click'}[b[1]]
    if b[0] == '&bt': return 'BT ' + b[2]
    if b[0] == '&out': return {'OUT_USB': 'USB', 'OUT_BLE': 'BLE'}[b[1]]
    if b[0] == '&none': return '—'
    raise ValueError(b)


SHEETS = [
    dict(slug='base', layer=0, stack=[0], title='BASE  基本配列', sub='通常の文字入力。L長押しで右手だけのクリック・スクロール。専用クリックも維持。', held=[],
         legend='青＝修飾   紫＝Hyper   水色＝Voice   黄＝右Fn   緑＝Mouse／L長押し   桃＝クリック   丸＝ボール',
         cards=[('専用クリックとドラッグ', ['Bの右隣の「左Click」を押す。', 'ドラッグ：左Clickを押したまま', 'ボールを動かす。']),
                ('専用キーで右クリック', ['右Fnを押したまま', '左Clickを押す → 右クリック。', '通常層に専用の右Clickはない。']),
                ('L長押しで右手マウス', ['L保持中 J＝左Click、K＝右Click。', 'L＋J保持とボールでドラッグ。', 'L＋H保持でスクロール。短押しはL。'])]),
    dict(slug='fn', layer=2, stack=[2, 0], title='FN  数字・記号・移動', sub='Lを離し、右Fnを保持。数字・記号・矢印に切替。左親指は専用Hyper。', held=[45],
         legend='色付き＝この層で変更   薄いキー＝Baseを継承   キー下部＝元の位置   右上＝Shift併用',
         cards=[('数字とUS記号', ['Q〜P → 1〜0 ／ S → -（長音）', 'Shift併用の記号は各キー右上。', 'Bksp位置のDelは前方削除。']),
                ('矢印と右クリック', ['H J K L → ← ↓ ↑ →', '左Click位置 → 右クリック。', 'Shift＋Fn＋矢印で範囲を選択。']),
                ('Function層を開く', ['① 右Fnを先に押し、そのまま保持。', '② 左下Esc位置の「F層」も保持。', 'このFnはMacのfn／地球儀とは別。'])]),
    dict(slug='mouse', layer=1, stack=[1, 0], title='MOUSE  従来のクリック・スクロール', sub='従来の左Mouseのみ保持した場合の図。L＋Hと併用した場合は、MouseとHの両方を離して終了。', held=[40],
         legend='緑＝この層のクリック   濃い緑＝押し続けるMouse   薄いキー＝Baseを継承',
         cards=[('3種類のクリック', ['Mouse＋F → 左クリック', 'Mouse＋D → 右クリック', 'Mouse＋S → 中央クリック']),
                ('ボールがスクロールになる', ['Mouse保持中はボールがスクロール。', '縦1/20・横1/2（v1.2と同じ）。', 'Scroll併用時はMouseとHを離す。']),
                ('ドラッグへ戻る', ['Mouseとスクロール用Hを離す。', 'L＋J、または専用左Clickを保持し、', 'ボールを動かす。Fn併用は別動作。'])]),
    dict(slug='function', layer=3, stack=[3, 2, 0], title='FUNCTION  Fキー・接続切替', sub='Lを離して、① 右Fnを保持 → ② 左下Esc位置も保持。逆順では開かない。', held=[38, 45],
         legend='紫＝Functionで変更   淡い黄＝Fnから継承   薄いキー＝Baseから継承',
         cards=[('F1〜F12', ['Q〜P → F1〜F10', '[ と ] の位置 → F11 と F12', '左HyperはFnではない。右Fnを使う。']),
                ('出力・接続先の切替', ['Z位置：USB ／ X位置：Bluetooth', 'A・S・D位置：BTプロファイル0・1・2', 'ペアリング消去ではない。入力先が変わる。']),
                ('終わるとき', ['操作キー → Esc位置 → Fnの順に離す。', '矢印などは押し続けているFnから継承。', 'この層を閉じてから通常入力へ戻る。'])]),
    dict(slug='rmouse', layer=4, stack=[4, 0], title='R MOUSE  J／Kでクリック・ドラッグ', sub='L（エル）を200ms保持。J＝左クリック、K＝右クリック。ボールは通常のポインタ移動。', held=[21],
         legend='濃い緑＝保持するL   緑＝J／Kクリック・Hスクロール切替   左Mouse・Fnは保持しない図',
         cards=[('クリックとドラッグ', ['L＋J → 左Click、L＋K → 右Click。', 'L＋Jを保持してボールで文章選択。', 'ドラッグ時はHと従来Mouseを離す。']),
                ('スクロールはHを追加', ['Lを保持したままHも保持する。', 'ボールで縦／横スクロール。', 'Hを離すと通常ポインタへ戻る。']),
                ('入力へ戻る', ['J／K／Hを離してからLを離す。', 'F／Dは透過。短押しは文字L。', 'Fn・Hyperの操作前にLを離す。'])]),
    dict(slug='scroll', layer=5, stack=[5, 4, 0], title='H SCROLL  L＋Hでスクロール', sub='Lを200ms保持してからHを押し、そのまま両方保持してボールを回す。Hに追加の長押し待ちはない。', held=[18, 21],
         legend='濃い緑＝保持するLとH   キー割当はRMouse／Baseを継承   従来Mouse・Fnは保持しない図',
         cards=[('右手だけでスクロール', ['薬指L＋人差し指H＋親指ボール。', '縦1/20・横1/2。速度・方向は維持。', '通常はHを先に、最後にLを離す。']),
                ('解除順の注意', ['Lを先に離してもH保持中はScroll。', 'Hを離せばScroll層は終了する。', '従来Mouseも保持中なら継続する。']),
                ('旧Jスクロールとの違い', ['L＋J＋ボールはドラッグに変更。', 'Hと従来Mouseを離し、L＋J保持で', 'ボールを動かすとドラッグになる。'])]),
]


def text(x, y, s, size=22, color=INK, weight='normal', anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(s)}</text>'


def rect(x, y, w, h, fill, stroke='none', radius=15, width=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def sheet_svg(spec, layers, positions, geometry, keymap_sha):
    accent = COLORS[spec['slug']]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<style>text{{font-family:{html.escape(FONT, quote=False)};}}</style>',
           '<title>' + html.escape(spec['title'] + ' — torabo-tsuki LP(M) v1.8 ソース図・実機未確認') + '</title>',
           rect(0, 0, W, H, '#F5F4EF', radius=0),
           text(65, 44, 'torabo-tsuki LP(M)  /  v1.8 ソース図・実機未確認：50キー＋右ボール', 23, MUTED),
           text(65, 108, spec['title'], 46, accent, 'bold'),
           rect(1517, 62, 214, 52, accent, radius=26), text(1624, 97, f'L{spec["layer"]} · M Layout', 24, 'white', 'bold', 'middle'),
           text(65, 154, spec['sub'], 25, INK),
           text(65, 200, spec['legend'], 21, MUTED),
           rect(45, 225, 1710, 568, 'white', '#DEE3E7', radius=24),
           text(80, 262, 'LEFT / 左手', 19, MUTED, 'bold'), text(1538, 262, 'RIGHT / 右手', 19, MUTED, 'bold'),
           '<g transform="translate(73,282)">']
    data = []
    for m, (li, g) in enumerate(zip(positions, geometry)):
        if m in BALL_POSITIONS:
            continue
        for effective_layer in spec['stack']:
            binding = layers[effective_layer][li]
            if binding[0] != '&trans': break
        main = label(binding)
        base = label(layers[0][li])
        changed = effective_layer == spec['layer'] and spec['layer'] != 0
        held = m in spec['held']
        fill, stroke, color = '#F1F4F7', '#CDD6DD', INK
        if spec['layer'] == 0:
            fill = '#FAFBFC'
            if binding == ('&lt', '4', 'L'): fill, stroke = '#DCF1ED', '#79BEB1'
            if binding[0] == '&mo': fill, stroke = ('#DCF1ED', '#79BEB1') if binding[1] == '1' else ('#FFF0D0', '#D9B36F')
            if binding[0] == '&mkp': fill, stroke = '#FFE3DE', '#DDA59B'
            if binding[0] == '&kp' and binding[1] in ('LCTRL','LSHFT','RSHFT','LALT','RALT','LGUI'): fill, stroke = '#E2EDFA', '#A3BFDC'
            if binding == HYPER_BINDING: fill, stroke = '#EFE3FB', '#B6A0CF'
            if binding == ('&kp', 'F13'): fill, stroke = '#DDF4F8', '#78BCC9'
        elif changed:
            fill, stroke = {'fn': ('#FFF0D0', '#D9B36F'), 'mouse': ('#DCF1ED', '#79BEB1'), 'function': ('#EFE3FB', '#B6A0CF'), 'rmouse': ('#DCF1ED', '#79BEB1'), 'scroll': ('#DCF1ED', '#79BEB1')}[spec['slug']]
        elif effective_layer == 2:
            fill, stroke = '#FFF7E8', '#DED1BB'
        if held: fill, stroke, color = accent, accent, 'white'
        w, h, x, y, rotation, rx, ry = g
        out.append(f'<g data-m-index="{m}" data-l-index="{li}" data-effective-layer="{effective_layer}" data-binding="{html.escape(" ".join(binding))}" transform="rotate({rotation / 100} {rx} {ry})">')
        out.append(rect(x+4, y+5, w-8, h-10, fill, stroke, 12, 1.5))
        font = 31 if len(main) <= 2 else 25 if len(main) <= 4 else 22
        if main in ('←','↓','↑','→'): font = 38
        out.append(text(x+w/2, y+53, main, font, color, 'bold', 'middle'))
        sub = '保持' if held else ('長押しMouse' if binding == ('&lt', '4', 'L') else ('元: '+base if main != base else ('F13' if binding == ('&kp', 'F13') else '')))
        if sub: out.append(text(x+w/2, y+78, sub, 15, color if held else MUTED, anchor='middle'))
        if binding[0] == '&kp' and binding[1] in SHIFT and not held:
            out.append(text(x+w-13, y+26, SHIFT[binding[1]], 17, MUTED, anchor='end'))
        out.append('</g>')
        data.append(dict(m=m, l=li, physical=g, binding=' '.join(binding), effective_layer=effective_layer,
                         label=main, base_label=base, held=held, changed_in_this_layer=changed))
    # Ball is not a key. The two source entries remain stored, but are not pressable.
    out.append('<g data-component="trackball" data-removed-m-indices="47 48">')
    out.append('<circle cx="1230" cy="395" r="79" fill="#E5EBEF" stroke="#8295A6" stroke-width="2"/>')
    out.append('<circle cx="1230" cy="395" r="62" fill="#BACAD5" stroke="#6B879A" stroke-width="2"/>')
    out.append('<ellipse cx="1210" cy="374" rx="20" ry="12" fill="#DEE8EE"/>')
    out.extend([text(1230, 407, 'BALL', 25, INK, 'bold', 'middle'), text(1230, 491, 'キーではありません', 17, MUTED, anchor='middle')])
    out.append('</g>')
    out.append('</g>')
    for i, (title, lines) in enumerate(spec['cards']):
        x, y = 65+i*563, 818
        out.append(rect(x, y, 545, 180, 'white', '#DEE3E7', radius=18))
        out.append(rect(x+20, y+23, 5, 26, accent, radius=2))
        out.append(text(x+38, y+47, title, 27, accent, 'bold'))
        for j, line in enumerate(lines): out.append(text(x+23, y+85+j*31, line, 21))
    out.extend([text(65, 1037, 'v1.8：L＋J／Kでクリック・ドラッグ、L＋Hでスクロール。従来Mouse・専用クリック・速度は維持。', 21, '#865F20'),
                text(65, 1072, 'ソース図（実機の読み戻しではない） / 縦1/20・横1/2 / ボール部分はキーなし / Source: '+keymap_sha[:12], 18, MUTED), '</svg>'])
    return '\n'.join(out), data


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-dir', type=Path, default=ROOT/'artifacts/diagrams')
    p.add_argument('--dry-run', action='store_true')
    args = p.parse_args()
    assert args.output_dir.is_absolute(), '--output-dir must be absolute'
    source, layers, positions, geometry = parse_sources()
    sha = hashlib.sha256(source.encode()).hexdigest()
    assert sha == EXPECTED_KEYMAP_SHA256, 'Firmware source changed: review diagram notes before regenerating'
    assert layers[0][positions[39]] == ('&kp', 'F13')
    assert layers[0][positions[46]] == ('&kp', 'RET')
    assert all(layers[n][positions[39]] == ('&trans',) for n in (1, 2, 3))
    assert layers[0][positions[44]] == HYPER_BINDING
    assert layers[0][positions[45]] == ('&mo', '2')
    assert all(layers[n][positions[44]] == ('&trans',) for n in (1, 2, 3))
    assert layers[0][positions[21]] == ('&lt', '4', 'L')
    mouse_bindings = {positions[18]: ('&mo', '5'), positions[19]: ('&mkp', 'LCLK'), positions[20]: ('&mkp', 'RCLK')}
    assert all(b == mouse_bindings.get(i, ('&trans',)) for i, b in enumerate(layers[4]))
    assert all(b == ('&trans',) for b in layers[5])
    assert re.search(r'layers\s*=\s*<1\s+5>', source)
    manifest = dict(profile=PROFILE, status='source-reference-device-unverified', keymap_sha256=sha, size=[W, H], diagram_revision='right-hand-mouse-2026-10-07', right_mouse=dict(m=21, l=positions[21], binding='&lt 4 L', hold_layer=4, tapping_term_ms=200, flavor='tap-preferred', clicks=[dict(m=m, l=positions[m], binding=' '.join(layers[4][positions[m]])) for m in (19, 20)], scroll=dict(m=18, l=positions[18], binding='&mo 5', hold_layer=5)), voice=dict(m=39, l=positions[39], binding='&kp F13', unchanged_from='hhkb-mac-v1.4'), source_position_count=52, mounted_switch_count=50, hyper=dict(m=44, l=positions[44], binding=' '.join(HYPER_BINDING), modifiers=['Ctrl', 'Alt', 'Cmd'], shift=False), fn_positions=[dict(m=45, l=positions[45])], mouse_scroll=dict(vertical='1/20', horizontal='1/2', active_layers=[1, 5], unchanged_speed_from='hhkb-mac-v1.2'), removed_positions=[dict(m=m, l=positions[m], stored_base_binding=' '.join(layers[0][positions[m]])) for m in sorted(BALL_POSITIONS)], hardware_evidence=['https://github.com/sekigon-gonnoc/torabo-tsuki-lp/blob/master/build-guide.md', 'https://github.com/sekigon-gonnoc/torabo-tsuki-lp/blob/master/pcb/M-size/torabo-tsuki-lp-M.kicad_pcb'], layers=[])
    for spec in SHEETS:
        svg, data = sheet_svg(spec, layers, positions, geometry, sha)
        name = 'torabo-tsuki-lp-m-v1.8-'+spec['slug']+'.svg'
        assert len(data) == 50
        assert not ({k["m"] for k in data} & BALL_POSITIONS)
        manifest['layers'].append(dict(slug=spec['slug'], file=name, stack=spec['stack'], keys=data))
        if not args.dry_run:
            args.output_dir.mkdir(parents=True, exist_ok=True)
            (args.output_dir/name).write_text(svg)
        print(('DRY RUN: ' if args.dry_run else 'Generated: ')+str(args.output_dir/name))
    if not args.dry_run:
        (args.output_dir/'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
