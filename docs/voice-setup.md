> **2026-09-17 11:50 JST 現在：本人依頼で右側を保存済みv1.4へ再転送。転送・sync成功、通常USB再認識を確認。Voice＝F13へ戻した。無線不応答は同日、Bluetoothプロファイル0選択後に本人が復旧を報告（運用ガイド／READMEの復旧記録参照）。左側・ペアリング情報は消去せず、消去操作の追加もしていない。MacBookの右Option→F13設定は維持。**

# v1.4 Voice — 右転送済み、Amical設定・音声動作は未確認

2026-09-16に本人が採用を承認。**09-16 22:36に右だけ転送済み。cp・sync成功、USB通常HID再認識を確認。PTTのF13表示は本人確認済み、内蔵右Option→F13を追加済み。Hands-freeと録音試験は未確認。** UI操作ツールの接続エラーによりPTT登録は本人が実施。v1.4のF13出力は本人確認済み、音声動作は未確認で、最後に打鍵確認した版はv1.3。`releases/hhkb-mac-v1.3/`と既存タグは変更しない。

## 採用する構成

| 対象 | 変更 |
|---|---|
| torabo | Base M39/L53、左下EscとMouseの間の補助Enterだけを`&kp F13`へ |
| MacBook内蔵 | 物理右OptionをF13へ変換。既存Karabinerの内蔵限定ルール1個で行う |
| Amical Push to talk | F13 |
| Amical Hands-free | F13＋Space |

F13を「Voice」と呼ぶ。Hyperの3修飾認識に依存しない。左Optionは通常用途のまま。toraboのKarabiner Modify eventsはOFFのままにし、BTTやRaycastに新しい中継処理は追加しない。

- 通常：Voiceを保持して話し、離して終了。
- 長文：**Voiceを先に保持→Spaceを追加→両方離す**。終了はVoiceを1回押す。
- Space先行では普通の空白が入る。Voice保持中のSpaceはIME変換ではなくHands-free切替。録音停止・貼付けを確認してから、IME確定や送信を行う。
- 左Space・右Space・左Hyper・右Fn・右Enter・両Shift・クリック・Mouse縦1/20／横1/2は変更しない。
- 上位3層は透過なので、**Voiceは全レイヤーでF13。Enterは右側の1個だけ**。Fn＋VoiceをEnterにする例外は今回は追加しない。

## 反対意見レビューと採用判断

独立レビューの結論は「用途はあるが、本人が普段使わない左補助EnterよりVoiceを優先してよい」。重大な到達不能はない。

1. 右手をボールに置いたまま左手だけでIME確定・ダイアログ実行する経路を失う。
2. 右Fnで数字を連続入力して確定する場合、FnとEnterを同じ右手で担当する。親指を持ち替えるか別指操作が必要になる場合がある。
3. 旧EnterのつもりでVoiceを押すと録音が始まる。キーをVoiceと明示する。短押しならマイクが絶対起動しない、とは扱わない。
4. Voice位置は左外側下段で、親指向けではない。保持の快適さは実機で確認する。
5. MacBookの右Optionを一般のOptionとして使えなくなる。通常用途は左Optionを使う。

Cmd／Shift／Ctrl／Hyper＋Enterは左の修飾キー＋右Enterで維持する。左Enterが実際に必要になったときだけ再検討し、予防的なコンボ・タップホールド・レイヤー例外は増やさない。

## ビルド済み候補

- 保存先：`artifacts/voice-v1.4-candidate/`（Git対象外、`candidate.json`に転送済み・音声確認待ちを記録）
- ソースSHA-256：`ab2eae4d6a25fd6e37146a42865a74686508f1e228954449d537668dae67ceae`
- 右UF2 SHA-256：`bc8ce3d1d77290b48bae4981f32f6795fe329bb578fade26c47bf14b9954c981`
- v1.3からのbinding差分は264個中1個だけ：Base L53 `&kp RET`→`&kp F13`。
- 固定依存で左右ビルド成功。**転送対象は右Centralのみ**。新しくビルドした左UF2は未採用・転送しない。
- 継続使用する左UF2：v1.3リリースに保存した`2735f7e8a217785f60260d58fc5266daa4b4c12225f8479c0929a136df3afae1`。

## 適用手順（右転送・PTT登録・Karabiner追加済み、Hands-freeと動作試験待ち）

1. ボールのある右側をMacへUSB直結し、物理側とUSB機器を照合する。別デバイスのシリアルポートを推測で使用しない。
2. READMEの手順で上記SHAの右UF2だけを転送し、再起動・通常HID復帰を確認。左転送・ペアリング消去・Studio Restoreは行わない。
3. Amicalの最新登録値をUIで記録する。Karabinerの実ファイル・選択プロファイルをバックアップする。DBや資格情報をこのrepoへ保存しない。
4. 既存Karabinerに、以下のルールを選択中プロファイルへ1個だけ追加する。rcmのsymlinkではなく実ファイルを編集する。外付けデバイスの設定は変えない。
5. AmicalのShortcutsでPTTへF13、Hands-freeへF13＋Spaceを登録し、表示を確認する。自動入力が捕捉されなければ本人が実キーを押す。登録待受けを放置しない。
6. 本人が両キーボードで開始・保持・解放・Hands-free開始／停止・貼付けを確認する。録音はエージェントが勝手に開始しない。F13の他アプリとの競合も実機確認する。
7. 右Enterと修飾Enter、右Fnの数字とEnter、Hyper＋J/K、Cmd＋右Space、クリック、スクロールを確認する。
8. 実施範囲を記録してから新リリースを作成し、図と運用ガイドの確認範囲を更新する。GitHub pushは対象を示して本人の了承後に行う。

```json
{
  "description": "Built-in right Option to Voice F13 (Amical)",
  "manipulators": [
    {
      "type": "basic",
      "from": { "key_code": "right_option", "modifiers": { "optional": ["any"] } },
      "to": [{ "key_code": "f13" }],
      "conditions": [{ "type": "device_if", "identifiers": [{ "is_built_in_keyboard": true }] }]
    }
  ]
}
```

## 戻す場合

右だけv1.3の保存UF2へ戻す。Karabinerは上記Voiceルールだけを外し、既存変更を丸ごと巻き戻さない。Amicalは適用直前に記録した値へ戻すか、本人合意のもと従来のRAlt PTTへ戻す。09-16午前のUIはPTT＝Ctrl Alt V、Hands-free＝RAlt Spaceだったため、「直前値＝従来RAlt」と決めつけない。

## 仕様根拠

- [Amical v1.11.3 F13を含む特殊キー](https://github.com/amicalhq/amical/blob/a6e1ec3a50168c92490d9faa712eaabe1353c91e/apps/desktop/src/utils/shortcut-constants.ts#L84-L119)
- [PTTからHands-freeへの切替テスト](https://github.com/amicalhq/amical/blob/a6e1ec3a50168c92490d9faa712eaabe1353c91e/apps/desktop/tests/main/shortcut-manager-ptt.test.ts#L24-L89)
- [Hands-free中のPTT押下で停止する処理](https://github.com/amicalhq/amical/blob/a6e1ec3a50168c92490d9faa712eaabe1353c91e/apps/desktop/src/main/managers/recording-state-machine.ts#L159-L221)
- [Karabinerの内蔵キーボード条件](https://karabiner-elements.pqrs.org/docs/json/complex-modifications-manipulator-definition/conditions/device/)

v1.11.3はUIでショートカットを空にする前提を置かない。Hands-freeは解除ではなくF13＋Spaceへ置換する。仕様確認と実機動作確認を区別する。

### 09-16 22:36の転送記録

`local-backup/right-voice-v1.4-flash-record-2026-09-16T22-36-26+0900.json`（Git対象外）。右のみ、旧左維持。UF2ハッシュは上記候補と一致。追記：F13表示は本人確認済み。BLE・音声・Studio・フラッシュ全領域読戻しは未確認。ソース先頭のNOT FLASHEDはビルド時点の注記であり、ビルドとの照合のため変更していない。現在地は本記録を参照する。
