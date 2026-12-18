> English overview: [README](../README.md). This file is the original Japanese operations log.

# torabo-tsuki LP(M) — hhkb-mac

> **2026-10-07：v1.8を右側へ転送済み・基本3操作を本人確認済み。L＋J/Kで左右クリック、L＋Hでスクロール。RMouseのF/Dは透過へ戻した。従来Mouse・専用クリック・速度・左側・Mac設定は維持。**

## v1.8：右手でJ/Kクリック・Hスクロール（右転送済み・基本3操作を本人確認済み）

本人が右手完結案のレビューを経て書き換えを承認。設定の採用と実機の動作確認は区別する。L長押しの仕組みを保ち、クリック位置とスクロールキーだけを変更した。

| 操作（Lは200ms保持してから） | v1.8の動作 |
|---|---|
| ボールのみ／L保持＋ボール | 通常のポインタ移動 |
| L＋J | 左クリック。Jを保持してボールでドラッグ・文章選択 |
| L＋K | 右クリック |
| L＋H保持＋ボール | 縦／横スクロール。Hに追加の長押し待ちはない |
| L＋F/D（他レイヤーなし） | 文字F/D。クリックではない |
| L短押し、従来Mouse＋F/D/S、専用Click、右Fn＋専用Click | 従来どおり |

- **移行時の注意**：旧L＋J＋ボールはスクロールではなくドラッグになる。スクロールはHへ移った。
- **解除**：J/K/Hを先に、最後にLを離す。Lを先に離しても、既に押したJ/K/Hは解放するまで継続する設計。ドラッグではHと従来Mouseを両方離す。Hと従来Mouseの片方が残ればスクロールは続く。
- **文字・ショートカット**：200ms以上Lを残す`lh/lj/lk`（`talk`・`milk`等）は実機確認が必要。Fn／Hyperの操作前にLを離す。L先行ではH/J/KがFnの矢印より優先し、DはFnで`=`、Functionで`BT_SEL 2`へ透過する。LなしのHyper＋J/Kは不変。
- **操作感**：H/Jは同じ人差し指。スクロールでは1キー移動し、左クリック保持とスクロールの併用は難しくなる。精密ドラッグ・通常入力の快適さは未確認。

**実装差分**：層4のD（L27）・F（L28）を`&trans`、H（L32）を`&mo 5`、J（L33）を`&mkp LCLK`、K（L34）を`&mkp RCLK`へ変更。層5は全透過のまま、表示名を`JScroll`→`Scroll`へ変更。新しいレイヤー・マクロ・自動判定は追加しない。

**確認済み**：固定依存の左右ビルド成功。生成DTSの差分はRMouseの5 bindingsと層5表示名のみ。その他のbindings、通常XY、スクロール縦1/20・横1/2、Lの200ms・tap-preferred、両Kconfig・依存は不変。UF2全ブロック・SHA、独立した実装・成果物レビュー、ソース図6枚の表示を確認。既存のビルド警告は残る。

**実機の状態**：右への転送と、Jで文章選択・Kで右クリック・Hでスクロールの基本3操作の本人確認が完了。解除順の例外・通常入力（F/D透過を含む）・修飾キーやFnとの併用・ダブルクリック・縦横別／USB/BLE別の動作、Studio保存配列の読み戻しは未確認。新ビルドの左は使用せず、ペアリング消去・Studio Restore・Mac設定変更も行っていない。

**10-07 09:53 JSTの転送記録**：本人がボールのある右側のOFF・USB接続を確認。通常USBのtoraboとシリアルポートを一意に照合し、1200 baudでブートローダへ移行。BLE Micro Pro／NRF52840-BMP-V1・外付けUSBボリューム・全1,022 UF2ブロック・SHAを検査して右のみ転送。コピー・sync・安全な取り出しはすべて終了コード0。記録：キーボードrepoの`local-backup/right-hand-mouse-v1.8-flash-record-2026-10-07.json`。取り出し直後の通常USB再認識は未確認。その後、本人が以下の基本3操作を確認した。フラッシュ全領域の読み戻しではない。

**10-07の本人確認**：「3つとも動いた」と回答。確認範囲は、①L長押し＋J保持＋ボールで文章選択、②L＋Kで右クリック、③L＋H保持＋ボールでスクロール。使用した通信方式・縦横それぞれの確認・通常入力や併用操作の網羅確認までは申告されていない。

- 右UF2：`releases/hhkb-mac-v1.8/torabo_tsuki_lp_right_central.uf2`（SHA-256 `895efa8bc46e160f50539782819695b04745753f724e8439613e1d415fcf6829`）。状態は[release.json](../releases/hhkb-mac-v1.8/release.json)、検証記録は`artifacts/right-hand-mouse-v1.8-candidate/verification.json`。
- [Base図](../docs/keymap/torabo-tsuki-lp-m-v1.8-base.svg) / [J/Kクリック図](../docs/keymap/torabo-tsuki-lp-m-v1.8-rmouse.svg) / [Hスクロール図](../docs/keymap/torabo-tsuki-lp-m-v1.8-scroll.svg) / [従来Mouse図](../docs/keymap/torabo-tsuki-lp-m-v1.8-mouse.svg) / [Fn図](../docs/keymap/torabo-tsuki-lp-m-v1.8-fn.svg) / [Function図](../docs/keymap/torabo-tsuki-lp-m-v1.8-function.svg)。ソース図であり実機の読み戻しではない。
- **復元先**：基本3操作を本人確認済みの`releases/hhkb-mac-v1.7/torabo_tsuki_lp_right_central.uf2`（SHA-256 `7be0c203913d99ab2155f22d9cd300ccb49f5cbeab490d49701c4f872b393c8b`）。旧版と左側は上書きしない。

以下はv1.7以前の履歴。

## v1.7：Lでマウス操作、Jでスクロール（右転送済み・基本3操作を本人確認済み）

本人がJ案への変更を承認。**右への転送と基本3操作の本人確認が完了**。初期化・Studio Restoreは行っていない。

**10-06 12:14 JSTの転送記録**：本人がボールのある右側のUSB接続を確認。通常USBのtoraboとシリアルポートを一意に照合し、1200 baudでブートローダへ移行。BLE Micro Pro／NRF52840-BMP-V1・外付けUSBボリューム・全1,022 UF2ブロック・SHAを検査して右のみ転送した。コピー・sync・安全な取り出しはすべて終了コード0。記録：`local-backup/right-mouse-layer-v1.7-flash-record-2026-10-06.json`。取り出し直後の通常USB再認識は未確認。その後、本人が以下の基本3操作を確認した。フラッシュ全領域の読み戻しではない。

**10-06の本人確認**：「3つとも動いた」と回答。確認範囲は、①L長押し＋F保持＋ボールで文章選択、②L＋J保持＋ボールでスクロール、③L＋Dで右クリック。使用した通信方式・縦横それぞれの確認・通常入力や併用操作の網羅確認までは申告されていない。

| 操作 | v1.7の動作 |
|---|---|
| ボールのみ／Lを200ms保持してボール | 通常のポインタ移動 |
| L保持→Fを押す／離す | 左クリックの押下／解放 |
| L＋Fを保持してボール | ドラッグ・文章選択（Jと従来Mouseは離す） |
| L保持→Dを押す／離す | 右クリックの押下／解放 |
| L保持→Jも保持してボール | 縦／横スクロール。Jに追加の長押し判定はない |
| Lを200ms未満で離す | 従来どおり文字L |
| 従来Mouse、中央左Click、右Fn＋中央 | 従来どおり |

- **解除はJ→Lの順**。Lを先に離してもJを離すまではスクロールが続く。その間、新たにF/Dを押してもRMouse層のクリックにはならない。既に押したF/D・Jの解放は、押下時の層に基づいて処理される。
- ドラッグではJと従来Mouseを離す。従来MouseとJScrollを併用した場合、片方を離してもスクロールは続き、両方を離すと終了する。
- Lの`tap-preferred`・200msは維持。Lを200ms以上残すロール入力では後続F/D/Jがクリック／スクロールになるため、`lf`・`ld`・`lj`を実機で確認する。
- Lを先に保持するとF/D/JはFn／Functionより優先。数字・矢印・接続切替の前にLを離す。Fnを先に保持→Lは従来どおり右矢印。
- **変更範囲**：層4をRMouseへ改称し、J（L33/M19）だけ`&trans`→`&mo 5`。全66キー透過のJScroll層5を追加。スクロール処理対象を`<1 4>`→`<1 5>`へ変更。Base〜Function、F/Dクリック、通常XY反転、スクロール縦1/20・横1/2、固定依存・Kconfigは不変。
- **確認済み**：固定依存の左右ビルド、生成DTSの限定差分、UF2全ブロック・SHA、通常XYと倍率、解除順の静的レビュー。これは実機試験ではない。既存の依存非推奨／Peripheral設定警告は残る。
- **未確認**：USB/BLE別・縦横別の動作、解除順の例外・修飾キー／Fn／従来Mouseとの併用・ダブルクリック・通常入力、Studio保存配列の読戻し。転送したのは右Centralだけ。新ビルドの左は使わず、実機の旧左を維持している。
- 右UF2：`releases/hhkb-mac-v1.7/torabo_tsuki_lp_right_central.uf2`（SHA-256 `7be0c203913d99ab2155f22d9cd300ccb49f5cbeab490d49701c4f872b393c8b`）。状態は[release.json](../releases/hhkb-mac-v1.7/release.json)、検証記録は`artifacts/mouse-layer-v1.7-candidate/verification.json`。
- [Base図](../docs/keymap/torabo-tsuki-lp-m-v1.7-base.svg) / [L＋F/D図](../docs/keymap/torabo-tsuki-lp-m-v1.7-rmouse.svg) / [L＋J図](../docs/keymap/torabo-tsuki-lp-m-v1.7-jscroll.svg) / [従来Mouse図](../docs/keymap/torabo-tsuki-lp-m-v1.7-mouse.svg) / [Fn図](../docs/keymap/torabo-tsuki-lp-m-v1.7-fn.svg) / [Function図](../docs/keymap/torabo-tsuki-lp-m-v1.7-function.svg)。すべてソース図であり、実機の読み戻しではない。

**復元先**：直前に転送していた`releases/hhkb-mac-v1.6/torabo_tsuki_lp_right_central.uf2`（SHA-256 `a90e78b02a38dfba10bb713529df36f3e26a1176dbb3b945480149d74e40e57e`）。旧版・左側・ペアリング・Mac設定を変更しない。配列が反映されなくても、保存状態を確認せずRestore／settings_resetを実行しない。GitHubへのpushは行っていない。

以下はv1.6以前の履歴。

## v1.6：L長押し＋F/Dクリック（右転送済み・動作確認待ち）

本人の「サブエージェントレビューで問題がなければ採用」という依頼に対応。採用とは設定の選択を指し、実機での使いやすさを確認した意味ではない。

**10-01 18:27の転送記録**：本人がボールのある右側と確認したOFF接続の`BLEMICROPRO`へ、ボード情報・全1,018 UF2ブロック・SHA（`a90e78b0`）を検査して右のみ転送。コピー・sync・安全な取り出しはすべて終了コード0。記録：キーボードrepoの`local-backup/right-l-scroll-clicks-v1.6-flash-record-2026-10-01.json`。通常起動・新クリック・保存配列の反映は未確認で、フラッシュ全領域の読み戻しではない。左側・Mac設定・ペアリングには触れていない。

| 操作 | 動作 |
|---|---|
| Lを200ms保持→Fを押す／離す | 左クリックの押下／解放 |
| Lを200ms保持→Dを押す／離す | 右クリックの押下／解放 |
| L保持中にボールを動かす | 従来どおり縦／横スクロール |
| Lを200ms未満で離す | 従来どおり文字L |
| 従来Mouse＋F/D/S、中央左Click、右Fn＋中央 | 従来どおり |

- 差分は5層×66 bindings中、**RScroll層4のD（L27/M15）とF（L28/M16）の2件だけ**。その他64位置は透過。Base〜Functionの264 bindings、Lの`tap-preferred`・200ms、スクロール倍率は不変。
- 通常は**F/Dを離してからLを離す**。押下時のレイヤー状態を解放時にも使用するため、Lを先に離してもボタン解放は失われない設計。ただし実機での解除順確認は未実施。
- **文字入力への注意**：L→F/Dを200ms以内に押しても、Lを200ms以上残すと保留中のF/Dがクリックになる。`lf` / `ld` を含む入力で誤クリックが気にならないか確認する。「通常入力への影響ゼロ」とはしない。
- **同時レイヤー**：L長押しを先行させたままFn／Functionも開くと、F/Dのクリックが優先し、Dは`=`／`BT_SEL 2`にならない。数字・接続切替の前にLを離す。Fnを先に保持→Lは従来どおり右矢印。
- **ドラッグ**：F/D・L・Mouseを離し、従来の中央左Clickを押しながらボールを動かす。L保持中のボールはスクロール。F保持からLだけを離してドラッグへ移る操作は、実機確認前のため標準手順にしない。
- Ctrl/Shift/Cmd/Hyperは透過し、修飾クリックとなる。アプリごとの結果、ダブルクリック、通常入力、USB/BLE別の動作、Studio保存配列の優先状態は実機確認待ち。
- **2名の独立レビュー完了**：挙動レビューは上記の制約を明記したうえで採用可、成果物・文書レビューは指摘なし。実機確認を代替するものではない。
- 固定依存で左右ビルド成功。Kconfigと固定依存はv1.5と同一、生成DTSの差分も上記2 bindingsだけ。**転送は右Centralのみ**。新ビルドの左UF2は使わず、実機の旧左を維持する。
- 右UF2：`releases/hhkb-mac-v1.6/torabo_tsuki_lp_right_central.uf2`（SHA-256先頭`a90e78b0`）。ビルド・静的確認記録：`artifacts/l-scroll-clicks-v1.6-candidate/`。版の状態は[release.json](../releases/hhkb-mac-v1.6/release.json)を参照。
- [Base図](../docs/keymap/torabo-tsuki-lp-m-v1.6-base.svg) / [L＋F/D図](../docs/keymap/torabo-tsuki-lp-m-v1.6-rscroll.svg) / [従来Mouse図](../docs/keymap/torabo-tsuki-lp-m-v1.6-mouse.svg) / [Fn図](../docs/keymap/torabo-tsuki-lp-m-v1.6-fn.svg) / [Function図](../docs/keymap/torabo-tsuki-lp-m-v1.6-function.svg)。図はソースの表示であり、実機の読み戻しではない。

**直前版への復元**：`releases/hhkb-mac-v1.5/torabo_tsuki_lp_right_central.uf2`（SHA-256 `8acc07cf3453201ea272a33aad6646d08c035569f253b8f27a23acee3b313471`）。左・ペアリング・Studio保存状態は変更しない。設定が反映されなくてもRestore／settings_resetは自動実行しない。

## v1.5：L長押しスクロール（右転送済み・Lスクロール確認済み）

**採用スナップショット**：キーボードrepoの`releases/hhkb-mac-v1.5/`に右UF2・ソース・固定依存・SHAを保存。左は実機で維持している旧版を同梱し、新ビルドの左は採用していない。確認範囲はL長押しスクロールの基本動作のみ。

- **L（エル、Kの右隣）を200ms未満で離すと文字入力、200ms保持するとボールがスクロール。** `tap-preferred`。Lの文字リピートは長押しスクロールに置き換わる。Cmd／Hyper＋Lも短押しで使う。Fnを先に保持してからLを押す右矢印は従来どおり。
- **クリックの位置・左右・ドラッグ操作、左下Mouse＋F/D/S、Voice・Hyper・Fn・両Space・Enterは維持。** スクロールは縦1/20・横1/2、通常カーソルとMac側の設定も変更なし。
- 既存264 bindings中、BaseのM21/L35だけを`&kp L`から`&lt 4 L`へ変更。内部に全66キー透過の`RScroll`層4を追加した。L保持だけではJ/KやF/D/Sをクリック化しない。
- 従来Mouseは層1、L長押しは層4を独立して保持し、どちらかが有効なら同一スクロール処理を1回だけ適用する。両方が有効になった後は片方を離しても継続し、両方を離すと終了。ドラッグ前に両方を離す。
- ビルド成果物：`artifacts/l-scroll-v1.5-candidate/`。**転送対象は右Centralだけ**。生成した左UF2は使わず、実機の旧左を維持する。Studio Restore、ペアリング消去、Mac設定変更、GitHubへのpushは行わない。
- 確認済み：固定依存の左右ビルド、既存割当の差分、入力処理のOR条件・解除順の静的確認。L長押しスクロールは本人確認済み。実機保存配列・L短押し・クリック・従来Mouse・接続方式別の動作は未確認。
- [Base図](../docs/keymap/torabo-tsuki-lp-m-v1.5-base.svg) / [Lスクロール図](../docs/keymap/torabo-tsuki-lp-m-v1.5-rscroll.svg) / [従来Mouse図](../docs/keymap/torabo-tsuki-lp-m-v1.5-mouse.svg) / [Fn図](../docs/keymap/torabo-tsuki-lp-m-v1.5-fn.svg) / [Function図](../docs/keymap/torabo-tsuki-lp-m-v1.5-function.svg)。すべてソースからの図であり実機の読み戻しではない。

### 2026-09-29の右転送記録

09:37〜09:38 JST、接続中のtoraboのUSBシリアルを一意に照合し、1200 baudでブートローダへ移行。BLE Micro Pro／NRF52840-BMP-V1とUF2の全1,018ブロック・SHAを検証し、右だけへ転送した。**コピー・sync・安全な取り出しは成功（終了コード0）。取り出し直後の通常USB再認識は未確認で、その後、本人が「スクロールできました」と報告。L長押しスクロールの基本動作を確認（使用した通信方式は未申告）。** 左側・Studio保存配列・ペアリング・Mac設定には触れていない。

- 右UF2 SHA-256：`8acc07cf3453201ea272a33aad6646d08c035569f253b8f27a23acee3b313471`
- 記録：`local-backup/right-l-scroll-v1.5-flash-record-2026-09-29.json`。ファーム全領域の読み戻しではない。
- 本人確認はL長押しスクロールの基本動作のみ。L短押し・解除・クリック・従来Mouseの網羅確認ではない。

### v1.5導入時の復元先

直前に実機へ転送したv1.4の右UF2は`artifacts/voice-v1.4-candidate/torabo_tsuki_lp_right_central.uf2`。SHA-256＝`bc8ce3d1d77290b48bae4981f32f6795fe329bb578fade26c47bf14b9954c981`。ソースも同ディレクトリの`keymap.keymap`に保持している。**`releases/hhkb-mac-v1.4/`は存在しないので復元先として使わない。** 左は書き直さない。

## v1.3〜v1.4の適用履歴

09-17には本人依頼でv1.4を右へ再転送し、通常USB再認識を確認した。同日の無線不応答は、Bluetoothプロファイル0選択後に本人が復旧を報告。左側・ペアリング情報は消去していない。以下の版別説明は当時の記録。

**常用プロファイル：`hhkb-mac` / 採用版：`v1.3`（2026-09-15、Hyper＋J/Kを本人確認）**

**次版v1.4：専用Voiceを2026-09-16に承認、右へ転送済み・音声未確認。** 編集ソースと新しい図はv1.4準備版。09-16 22:36に右だけ転送、cp・sync成功とUSB通常再認識を確認。v1.3の打鍵確認とv1.4の転送確認を区別する。本人がPTTのF13表示を確認し、MacBook内蔵右Option→F13を追加済み。Hands-free登録と録音試験は未確認。[採用した音声設計・設定順序](../docs/voice-setup.md)

GitHub：[`yshrkume/zmk-keyboard-torabo-tsuki-lp`](https://github.com/yshrkume/zmk-keyboard-torabo-tsuki-lp)（独立repo）。メーカー由来の履歴・LICENSEは維持する。

右トラックボール・50キー。右が **Central**、左が **Peripheral**。両方にCentralを書かない。
v1.2はMouseを押した上下スクロールを直前版の80％へ調整し、本人が「これくらいでいいよ」と採用した版。**v1.3は左Fnだけを左親指の専用Hyperへ変更する決定済み配列で、右Fn・左右Space・クリック・スクロールを維持する。** 本人がHyper＋J/Kの窓操作に「できた」と回答。**確認範囲はこの基本操作で、全キー・更新後BLE・Studio読戻しまでの保証ではない。** 配列図は編集ソースを示すもので、実機から読んだ状態ではない。

## まず見るもの

| 対象 | 正本 / 保存先 |
|---|---|
| 編集する配列・スクロール処理 | [`config/keymap.keymap`](../config/keymap.keymap)：v1.8、右転送済み・基本3操作を本人確認済み |
| ビルド依存 | [`config/west.yml`](../config/west.yml)：採用時の全依存コミットを固定 |
| 対象の左右・ビルド方法 | [`build.yaml`](../build.yaml) / [`tools/build-local.sh`](../tools/build-local.sh) |
| **採用設定・UF2・ソース・SHA・状態** | [`releases/hhkb-mac-v1.8/`](../releases/hhkb-mac-v1.8/)：右転送済み・基本3操作を本人確認済み / [`release.json`](../releases/hhkb-mac-v1.8/release.json) |
| 直前の転送版・復元先 | [`releases/hhkb-mac-v1.7/`](../releases/hhkb-mac-v1.7/)：L＋F/Dクリック・L＋Jスクロール、基本3操作を本人確認済み |
| Hyper導入前への復帰用 | [`releases/hhkb-mac-v1.2/`](../releases/hhkb-mac-v1.2/)：変更しない |
| v1.3の4層の配列図（Hyper基本動作確認済み） | [Base](../docs/keymap/torabo-tsuki-lp-m-v1.3-base.svg) / [Fn](../docs/keymap/torabo-tsuki-lp-m-v1.3-fn.svg) / [Mouse](../docs/keymap/torabo-tsuki-lp-m-v1.3-mouse.svg) / [Function](../docs/keymap/torabo-tsuki-lp-m-v1.3-function.svg) |
| v1.4の4層の配列図（右へ転送済・音声設定前） | [Base](../docs/keymap/torabo-tsuki-lp-m-v1.4-base.svg) / [Fn](../docs/keymap/torabo-tsuki-lp-m-v1.4-fn.svg) / [Mouse](../docs/keymap/torabo-tsuki-lp-m-v1.4-mouse.svg) / [Function](../docs/keymap/torabo-tsuki-lp-m-v1.4-function.svg) |
| v1.4ビルド済み候補 | `artifacts/voice-v1.4-candidate/`：22:36に右を転送。音声動作未確認。旧左UF2を置き換えない |
| 新しいビルド結果 | `artifacts/local-build/`：未採用。採用版を上書きしない |
| 過去の試用・ローカル調査記録 | `artifacts/*candidate/` / `local-backup/`：正本ではなくGit対象外 |

`config/`は次に編集する正本、`releases/`は採用時点の**変更しないスナップショット**。同じ変更を両方へ手で適用しない。現在の設定は候補フォルダを探さなくても復元できる。

## プロファイルを混同しない

- **`hhkb-mac`**：この構成の管理名。キーボードに追加のプロファイル切替機能を作ったわけではない。
- **Base / Mouse / NumNav / Function / RMouse / Scroll**：v1.8の6レイヤー。L保持は層4のRMouse、L＋H保持は層5のScroll。従来Mouseは層1のまま。v1.8は右転送済み・基本3操作を本人確認済み。
- **Bluetooth 0 / 1 / 2**：接続先の枠。配列や左右の役割を変更しない。現在どの枠にどの機器が登録されているかは未読取なので、Mac＝0とは決めつけない。
- **KarabinerのDefault profile**：Mac側の設定。キーボードのBluetooth枠とは別物。

接続先を追加したら「枠番号・機器の呼び名・確認日」だけを私用台帳に記録する。Bluetoothアドレス・ペアリング鍵は共有しない。[ZMK Bluetooth仕様](https://zmk.dev/docs/keymaps/behaviors/bluetooth)

## v1.3の操作

変更はBaseの **M44 / L58の1キーだけ**：`&mo 2` → `&kp LC(LA(LGUI))`。左Spaceの右隣がHyper、右親指のM45 / L59だけがFnになる。Hyperは押している間 **Ctrl＋Option＋Command、Shiftなし**を送る。[ZMKの複合修飾キー](https://zmk.dev/docs/keymaps/modifiers)

- 左の普段使いSpaceと、Nの左にある右の補助Spaceを両方維持。左Cmd＋右SpaceでRaycast。
- 左Hyper＋J / K：左右半分、H / L：左右2/3、U / I / O：3分割、右Enter：最大化、Tab：ウィンドウ切替（既存Raycast設定）。
- 左Hyper＋右Fn＋Q / W / E：Hyper＋1 / 2 / 3。音声デバイス切替は物理3キーになる。
- 右Fn＋S：`-`（日本語入力中の長音）。右Fn＋Q〜P：数字、右Fn＋H/J/K/L：矢印。
- Fnを左手だけで使う経路はなくなる。右Fn＋右側の数字・矢印は右親指と右の他指の同時押し。右手でボールを操作しながらのFn保持も制約になるため、実機で確認する。
- タップ／ホールド兼用・コンボ・ワンショットは追加しない。両Enter・両Shift・Cmd・Ctrl・Alt・Mouse・左Clickは動かさない。
- toraboはZMKから3修飾を直接送る。MacBookは既存のKarabiner右Command方式を維持し、toraboの`Modify events`をONにしない。ZMKのHyperは通常の修飾なので矢印にも掛かるが、MacBookの旧Karabiner方式は対象キー列挙型であり完全同一ではない。

```dts
// Mouse layer 1 only; Base cursor processing is unchanged.
input-processors = <&zip_y_scaler 1 10 &zip_xy_to_scroll_mapper &zip_scroll_scaler 1 2>;
```

- Mouse保持：縦1/20、横1/2（センサーの入力値に対する倍率）。通常カーソルは変更しない。
- BaseのB右隣：左クリック。Fn＋同じキー：右クリック。
- Mouse＋F / D / S：左 / 右 / 中クリック。
- **右Fn**：数字・記号・矢印。右Fnを先に保持→左下Esc位置も保持：Function。左HyperではFunctionへ入れない。
- Function＋Z / X：USB / Bluetooth出力。Function＋A / S / D：BT 0 / 1 / 2。
- **右Altは物理キーなしのまま**。Amicalの音声入力割当は今回のファーム変更に含めない。右ボール部分のデータ上のRGUI/RALTを実際に押せるキーと解釈しない。ZMKのFnはMacのfn／地球儀とは別物。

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
- **v1.2ソース**からの再ビルドでは、右UF2が採用版とバイト完全一致することを確認済み。現編集ソースはv1.8であり、過去版とのバイト一致は期待しない。
- 左は初回の旧ソースで動いているため、現在の共通ソースから生成した左UF2は採用版とSHAが異なる。ビルド成功のみで未採用・未転送。復元には必ず`releases/`の既存左UF2を使う。左の元ソースも`left-keymap.keymap`として同梱した。
- GitHub Actionsの対象もこの左右だけ。**手動実行（workflow_dispatch）のみ**で、pushでは起動しない。CIは未実行で、ホスト側のビルドイメージもローカルの固定digestと同一とは保証しない。復元にはCIの最新成果物ではなく採用版を使う。

## v1.3のビルド記録・適用手順

2026-09-15、固定依存で左右ともビルド成功。**17:05 JSTに右Centralへ転送済み（cp・sync終了コード0）、USB通常HIDへの復帰を確認。Hyper＋J/Kは本人確認済み。それ以外の打鍵・更新後BLE・Studio読取は未確認**。採用版は`releases/hhkb-mac-v1.3/`に保存。キーボードrepoの`master`と採用タグ`hhkb-mac-v1.3`を非公開GitHubへ保存済み。

| 対象 | SHA-256 |
|---|---|
| `releases/hhkb-mac-v1.3/keymap.keymap`（v1.3スナップショット） | `63b0b40b68a01cbbb67c684ecad3736128b1a26589eaf0a6638ae7f16127988f` |
| `releases/hhkb-mac-v1.3/torabo_tsuki_lp_right_central.uf2` | `6bc2bf1fc5e0f3721519182b9e687dc4a8ef15b0e2b8f66213783d52e64cb59d` |

1. **ボールのある右側だけ**をMacへUSB接続し、USB機器と物理側を確認する。別のUSBシリアル機器をtoraboだと推測しない。
2. 下の書き込み手順で、**上表のv1.3右UF2**を転送する。左のキー変更でも配列を処理するのは右Central。左Peripheralは現在のままにする。
3. Hyper保持→J→K→Lを離さず連続操作し、毎回3修飾が続くこと・Hyperを離すと通常入力へ戻ることを確認する。Shiftは含まれない。
4. 左Space、左Cmd＋右Space、右Fn＋S、右Fn＋右側数字／矢印、Shift＋右Fn＋矢印、Functionの出入り、Hyper＋右Fn＋Q/W/E、クリックとMouse縦横を確認する。
5. USB/BLE・再起動後も確認する。ソースのHyperが反映されなければStudio保存配列を調べる。**いきなりRestore／settings_resetしない**。
6. 確認した操作と未確認事項を記録する。今回は本人のHyper＋J/K確認後にv1.3を保存。未確認の全キー・BLE等を確認済み扱いしない。

転送記録：`local-backup/right-hyper-v1.3-flash-record-2026-09-15T17-05-13+0900.json`（Git対象外）。これはファイル転送とUSB再認識の記録。後続のHyper＋J/K本人確認は採用版`release.json`に記録し、フラッシュ全領域読戻しとは区別する。左への転送、ペアリング消去、Studio Restoreは行っていない。

`artifacts/`はGit対象外。再生成できるソースと固定依存を保存し、候補UF2を採用済みフォルダへ混ぜない。

## v1.2への復元・共通の書き込み操作

**現行v1.3の復元には`releases/hhkb-mac-v1.3/`を使う。** Hyper導入前の左右Fn構成へ戻す場合だけ、下表の`releases/hhkb-mac-v1.2/`を使う。同名UF2でも右ファイルの中身は異なる。左は両版とも初回転送版のまま。ソース内の「確認待ち」はビルド時点の注記であり、最新の確認範囲は各版の`release.json`を参照する。

| 物理側 | 旧v1.2復帰用ディレクトリ内のファイル | SHA-256 |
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

- `origin`：自分のrepo。通常のpush先。
- `upstream`：メーカーの公開repo。参照・更新比較用であり、push先ではない。
- 常用ブランチは`main`。採用タグ`hhkb-mac-v1.2`・`hhkb-mac-v1.3`は固定し、移動・上書きしない。
- 内容の変更は確認してコミット後、対象ブランチだけpushする。新しい採用タグも名前を指定して送る。`--mirror`・`--force`・無差別な`--tags`は使わない。

```sh
set -eu
REPO='/absolute/path/to/zmk-keyboard-torabo-tsuki-lp'
git -C "$REPO" status --short
git -C "$REPO" push origin main
# 新しい採用版を作成したときだけ、そのタグを明示してpushする。
```

共有するファイルは追跡対象に限定。`artifacts/`・`local-backup/`・Mac設定のDB・ペアリング情報・Vault全体を追加しない。資格情報を置かない。2026-12-18に全履歴・個人設定・作者情報・配布物を再確認したうえで公開した。

## 採用履歴

| 日付 | 版 | 採用内容 |
|---|---|---|
| 2026-09-15 | hhkb-mac v1.3 | 左Fnだけを専用Hyperへ変更。17:05に右だけ転送、USB再認識、Hyper＋J/Kを本人確認。両Space・右Fn・スクロール維持、左旧版継続。全キー・更新後BLE・Studio読取は未確認 |
| 2026-09-15 | hhkb-mac v1.2 | 右Mouse縦1/20を本人採用。横1/2・Base・キー配置不変。右UF2転送、USB/BLEの通常HID確認済み。左は既存版。全領域読戻し・Studio読取は未実施 |

メーカーの[torabo-tsuki LP](https://github.com/sekigon-gonnoc/torabo-tsuki-lp)および元ファームウェアに基づく個人用構成。ライセンスは[LICENSE](../LICENSE)を参照。

### 2026-09-17：Bluetooth送信先の復旧記録

- 本人が「繋がりました」、使用した選択キーは「A」と報告。Mac用の送信先は**Bluetoothプロファイル0**。
- 復旧操作：**右Fnを保持 → 左下Escも保持 → Aを1回押す → 全部離す**。A＝`BT_SEL 0`、S＝1、D＝2。Xの`OUT_BLE`は通信方式の選択であり、送信先プロファイルの選択とは別。
- 接続済み表示でも、選択中プロファイルが別ならこのMacへ入力されない。選択は再起動・通常のファーム再転送後も残る。今回の原因は送信先のずれと整合するが、変更前の実機プロファイル番号は読み取っておらず断定しない。
- v1.3への比較復元では改善せず、v1.4へ戻した後のプロファイル0選択で復旧。ペアリング削除・全設定リセットは実施していない。
- 左右全キー・ボール・スクロールの網羅確認は未完了。直後の上下スクロールについての発言は途中のため、症状を確認してから対応する。
- 仕様根拠：[ZMK Bluetooth profiles](https://zmk.dev/docs/keymaps/behaviors/bluetooth)。
