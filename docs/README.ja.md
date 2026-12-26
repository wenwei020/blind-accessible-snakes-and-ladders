# アクセシブル蛇と梯子ゲーム (Blind-Accessible Snakes & Ladders)

**視覚障害のある方も晴眼の家族や友人も一緒に楽しめる、スクリーンリーダー最適化・16言語対応・オフライン完結の木製ボードゲーム。**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português](README.pt.md) | [Español](README.es.md) | **日本語** | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | [Nederlands](README.nl.md)

---

## 今すぐプレイ ＆ オフライン単一ファイル

- **ブラウザですぐ遊ぶ：** [**オンライン版を開く (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **完全オフライン単一HTMLをダウンロード：** [**`blind-accessible-snakes-and-ladders.html` を取得**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest)（約 1.3 MB・ネット不要・ダブルクリックで起動）。

---

## 制作者と制作への想い

> 作者は中国の全盲のマッサージ師 **V60^&845**。ハンドドリップコーヒーと Hi-Fi オーディオを愛する作者が、視覚障害者のリラックスと家族・友人との楽しい交流を増やすために制作しました。

音声読み上げの明瞭さと落ち着いた本物の効果音、公正なルールを最優先し、ぬくもりある木製ボードデザインで仕上げています。

---

## アクセシビリティ・読み上げ対応

- **主な対応環境：** NVDA、JAWS、Windows ナレーター、VoiceOver、TalkBack。
- **読み上げを遮らない操作：** `Enter` / `Space`（または `Alt + R`）でフォーカスを奪わずにサイコロを振り、出目・移動・跳ね返り・はしご・ヘビを順番通り読み上げます。
- **セマンティック 10×10 盤面 (`role="grid"`)：** 矢印キーで 1〜100 マスの状態を自由に確認できます。
- **本物のアコースティック音響：** クラシックギター（*El Noi de la Mare*・一定の小音量 `0.14`）と木製・サイコロの効果音を内蔵。
- **16 言語自動判定（アラビア語 RTL 対応）。**

---

## フェアなゲームルール

- **8本のはしごと6匹のヘビ**を交差なしでバランス配置（平均約 24 ラウンド）。
- **暗号論的乱数 (`crypto.getRandomValues`)** による公平な出目と先攻・後攻の交代。
- **同ラウンド追いつきチャンス：** 先攻が先に 100 に到達しても後攻に 1 回の同点機会があり、引き分けも成立します。
- **ぴったりゴールと跳ね返り：** 100 を超えると跳ね返り、戻った先のはしごやヘビも有効です。
- **2人対戦（ローカル）または CPU 対戦**、自動・手動サイコロ切替対応。

---

## キーボードショートカット

| キー | 機能 |
|---|---|
| `Enter` / `Space` | ゲーム開始／フォーカスを保ったままサイコロを振る |
| `矢印キー` | 1〜100 のマス目を確認 |
| `Alt + R` | どこからでもサイコロを振る |
| `Alt + P` | 現在のコマ位置と手番を読み上げる |
| `Alt + M` | 2人対戦 / CPU 対戦を切り替え |
| `Alt + B` | BGM のオン・オフ |

---

## 翻訳の追加・ビルド方法

`src/i18n_data.js` と `src/game_template.html` に言語を追加し、以下で `index.html` を再生成できます：

```bash
python src/assemble_game.py
```

---

## ライセンスと音源クレジット

**GNU GPL-3.0** ライセンス（[`../LICENSE`](../LICENSE)、著作者 **V60^&845**）。CC0 / パブリックドメイン音源の詳細は [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md) をご覧ください。
