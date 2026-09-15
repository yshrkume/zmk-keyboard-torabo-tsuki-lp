# torabo-tsuki LP(M) — hhkb-mac

**常用プロファイル：`hhkb-mac` / 採用版：`v1.2`（2026-09-15）**

GitHub：[`yshrkume/zmk-keyboard-torabo-tsuki-lp`](https://github.com/yshrkume/zmk-keyboard-torabo-tsuki-lp)（**非公開・独立repo**）。メーカー由来の履歴・LICENSEは維持する。

右トラックボール・50キー。右が **Central**、左が **Peripheral**。両方にCentralを書かない。
キー配置はv1.1のまま、Mouseを押した上下スクロールを直前版の80％へ調整。本人が「これくらいでいいよ」と採用した。**採用確認はスクロールの操作感についてで、全キー・全ショートカットの動作保証ではない。**

## まず見るもの

| 対象 | 正本 / 保存先 |
|---|---|
| 編集する配列・スクロール処理 | [`config/keymap.keymap`](config/keymap.keymap) |
| ビルド依存 | [`config/west.yml`](config/west.yml)：採用時の全依存コミットを固定 |
| 対象の左右・ビルド方法 | [`build.yaml`](build.yaml) / [`tools/build-local.sh`](tools/build-local.sh) |
| **採用済みUF2・ソーススナップショット・SHA・状態** | [`releases/hhkb-mac-v1.2/`](releases/hhkb-mac-v1.2/) / [`release.json`](releases/hhkb-mac-v1.2/release.json) |
| 4層の配列図 | [Base](docs/keymap/torabo-tsuki-lp-m-v1.1-base.svg) / [Fn](docs/keymap/torabo-tsuki-lp-m-v1.1-fn.svg) / [Mouse](docs/keymap/torabo-tsuki-lp-m-v1.1-mouse.svg) / [Function](docs/keymap/torabo-tsuki-lp-m-v1.1-function.svg) |
| 新しいビルド結果 | `artifacts/local-build/`：未採用。採用版を上書きしない |
| 過去の試用・ローカル調査記録 | `artifacts/*candidate/` / `local-backup/`：正本ではなくGit対象外 |

`config/`は次に編集する正本、`releases/`は採用時点の**変更しないスナップショット**。同じ変更を両方へ手で適用しない。現在の設定は候補フォルダを探さなくても復元できる。

## プロファイルを混同しない

- **`hhkb-mac`**：この構成の管理名。キーボードに追加のプロファイル切替機能を作ったわけではない。
- **Base / Mouse / NumNav / Function**：1つの配列内のレイヤー。
- **Bluetooth 0 / 1 / 2**：接続先の枠。配列や左右の役割を変更しない。現在どの枠にどの機器が登録されているかは未読取なので、Mac＝0とは決めつけない。
- **KarabinerのDefault profile**：Mac側の設定。キーボードのBluetooth枠とは別物。

接続先を追加したら「枠番号・機器の呼び名・確認日」だけを私用台帳に記録する。Bluetoothアドレス・ペアリング鍵は共有しない。[ZMK Bluetooth仕様](https://zmk.dev/docs/keymaps/behaviors/bluetooth)

## 現在の設定と操作

```dts
// Mouse layer 1 only; Base cursor processing is unchanged.
input-processors = <&zip_y_scaler 1 10 &zip_xy_to_scroll_mapper &zip_scroll_scaler 1 2>;
```

- Mouse保持：縦1/20、横1/2（センサーの入力値に対する倍率）。通常カーソルは変更しない。
- BaseのB右隣：左クリック。Fn＋同じキー：右クリック。
- Mouse＋F / D / S：左 / 右 / 中クリック。
- Fn：数字・記号・矢印。Fnを先に保持→左下Esc位置も保持：Function。
- Function＋Z / X：USB / Bluetooth出力。Function＋A / S / D：BT 0 / 1 / 2。
- **Hyper / 右Altは物理キーがないため未割当**。右ボール部分のデータ上のRGUI/RALTを実際に押せるキーと解釈しない。

Mの配列データは52位置、右ボールでM47・M48の2スイッチがなくなり実装は50キー。ソースはメーカー互換の66 bindingsを保持している。

## 設定の担当

| 担当 | 置くもの | 置かないもの |
|---|---|---|
| ZMK（このrepo） | 物理配列、Fn/Mouse層、クリック、ボールのスクロール倍率 | アプリ別の起動やウィンドウ配置 |
| Karabiner（既存dotfiles） | Mac内蔵キーの補正、既存の機器別変換 | 今回のスクロール減速の二重設定 |
| Raycast等のアプリ | アプリ起動・ウィンドウ操作など既存ホットキー | ボール速度の補正 |
| BetterTouchTool | 既存ジェスチャ・アプリ例外 | 今回のための新しいスクロール補正 |
| Obsidian運用ガイド | 操作、担当、未解決事項、変更理由 | ソースの手動複製 |

MacBook単体用と外付け用にアプリのショートカットを複製しない。違いは必要な機器別変換に限定する。今回はMac側の設定・プロファイルを変更していない。

## Studioは別の保存状態

**管理の正本はGitの`.keymap`に一本化する。Studioを無断で第二の編集元にしない。**

Studioは実機確認や一時試用に使えるが、保存配列はソースと別に保持される。Studioで変更する場合は、変更前の各層・behavior/parameter・選択レイアウトを記録し、採用した変更を必ずソースへ戻す。完全なエクスポートがあると仮定しない。

**現在のStudio保存配列は未読取。** 全キーがこのソースと一致するとは断定していない。通常のファーム更新は保存配列・ペアリングを消さない。ソースの配列を採用したいのに保存配列が優先される場合に限り、記録・本人確認の後にRestore Stock Settingsを検討する。スクロール調整のたびにRestoreや`settings_reset`をしない。

[Studioの保存配列とソースの関係](https://zmk.dev/docs/features/studio) / [永続設定](https://zmk.dev/docs/config/settings)

## 再ビルド

DockerとGitを用意し、下記の`REPO`をclone先の**絶対パス**にする。

```sh
set -eu
REPO='/absolute/path/to/zmk-keyboard-torabo-tsuki-lp'
/bin/sh "$REPO/tools/build-local.sh" --dry-run right
/bin/sh "$REPO/tools/build-local.sh" right
```

- 対応構成は右ボールのみ。左右の2ファイルを生成するが、自動書き込みはしない。
- Dockerイメージdigestと`config/west.yml`の全依存SHAを固定。`west update`はこの固定値への同期であり、main/v0.3の最新へ進めない。
- 依存に未コミット変更があれば停止する。初回は依存の取得にネットワーク・容量が必要。
- 成果物は`artifacts/local-build/`。依存一覧・DTS・Kconfig・SHAも保存する。
- 正規ソースからの再ビルドで、右UF2は採用版とバイト完全一致を確認済み。
- 左は初回の旧ソースで動いているため、現在の共通ソースから生成した左UF2は採用版とSHAが異なる。ビルド成功のみで未採用・未転送。復元には必ず`releases/`の既存左UF2を使う。左の元ソースも`left-keymap.keymap`として同梱した。
- GitHub Actionsの対象もこの左右だけ。**手動実行（workflow_dispatch）のみ**で、pushでは起動しない。CIは未実行で、ホスト側のビルドイメージもローカルの固定digestと同一とは保証しない。復元にはCIの最新成果物ではなく採用版を使う。

## 復元・書き込み

**設定はすでに適用済み。管理整備のための再書き込みは不要。** 復元するときは`releases/hhkb-mac-v1.2/`のUF2を使う。古い`artifacts/`直下の同名ファイルと取り違えない。

| 物理側 | 採用版ディレクトリ内のファイル | SHA-256 |
|---|---|---|
| 右・ボールあり・Central | `torabo_tsuki_lp_right_central.uf2` | `6caf931cd09a8a9541440189af2484adc6b7c1d730b3a0b0b19874be2d45dd6d` |
| 左・ボールなし・Peripheral | `torabo_tsuki_lp_left_peripheral.uf2` | `2735f7e8a217785f60260d58fc5266daa4b4c12225f8479c0929a136df3afae1` |

右のキー配列・今回のスクロールだけの変更は右側が対象。初回セットアップ・左右共通プロトコルの更新・復旧で両側が必要な場合は、それぞれに対応する別のUF2を用いる。左の採用UF2は初回転送分をそのまま保存した。

1. 採用版のSHAと物理側を確認。対象の片側だけを接続する。
2. USBを抜く→その側の電源OFF→USB接続。`BLEMICROPRO`を確認する。
3. `INFO_UF2.TXT`がBLE Micro Pro / `NRF52840-BMP-V1`であることを確認。INFOだけでは左右は分からない。
4. 対応UF2を`FIRMWARE.UF2`として転送。Macでは`cp -X`を使用した実績がある。コピーエラー時は停止し、連続で繰り返さない。
5. 完了を待ち、同期・安全な取り出し。USBを抜く→ON→再接続する。
6. 通常入力・左右のキー・ボール・クリック・Mouse縦横を確認する。ペアリング消去やRestoreは自動実行しない。

接続中の右側から1200 baudのCDCトリガーで移行した実績もあるが、対象ポートの一意な確認が前提。`/dev/cu.*`を推測して使わず、分からなければ物理操作を使う。[メーカー手順](https://github.com/sekigon-gonnoc/torabo-tsuki-lp/blob/master/build-guide.md)

**UF2は実行コードの保存であり、Studio保存設定・Bluetoothペアリング・Mac設定の完全バックアップではない。**

## 変更の残し方

1. 常用プロファイルは`hhkb-mac`の1つ。実験はGitの作業ブランチで行い、採用版を編集しない。
2. 変更理由・変更前後・影響範囲を記録し、`config/keymap.keymap`を変更する。1回に1種類を変える。
3. ビルド→差分・左右・SHA確認→必要な片側へ転送→本人が試用する。
4. 採用時のみ新しい`releases/hhkb-mac-vX.Y/`にUF2・ソース・固定依存・SHA・採用範囲を保存する。旧版は残す。
5. READMEの採用版、配列図、Obsidianの現在地を更新し、Conventional Commitでローカル保存する。
6. `artifacts/`や`local-backup/`をまとめて公開しない。アプリ設定のエクスポートは非公開で別管理し、共有前に個人情報・資格情報を確認する。

## GitHubへの保存

- `origin`：自分の非公開repo。通常のpush先。
- `upstream`：メーカーの公開repo。参照・更新比較用であり、push先ではない。
- 常用ブランチは`master`。採用タグ`hhkb-mac-v1.2`は固定し、移動・上書きしない。
- 内容の変更は確認してコミット後、対象ブランチだけpushする。新しい採用タグも名前を指定して送る。`--mirror`・`--force`・無差別な`--tags`は使わない。

```sh
set -eu
REPO='/absolute/path/to/zmk-keyboard-torabo-tsuki-lp'
git -C "$REPO" status --short
git -C "$REPO" push origin master
# 新しい採用版を作成したときだけ、そのタグを明示してpushする。
```

共有するファイルは追跡対象に限定。`artifacts/`・`local-backup/`・Mac設定のDB・ペアリング情報・Vault全体を追加しない。非公開でも資格情報を置かない。公開へ切り替える場合は、全履歴・個人設定・作者情報・配布物を再確認し、本人確認後に行う。

## 採用履歴

| 日付 | 版 | 採用内容 |
|---|---|---|
| 2026-09-15 | hhkb-mac v1.2 | 右Mouse縦1/20を本人採用。横1/2・Base・キー配置不変。右UF2転送、USB/BLEの通常HID確認済み。左は既存版。全領域読戻し・Studio読取は未実施 |

メーカーの[torabo-tsuki LP](https://github.com/sekigon-gonnoc/torabo-tsuki-lp)および元ファームウェアに基づく個人用構成。ライセンスは[LICENSE](LICENSE)を参照。
