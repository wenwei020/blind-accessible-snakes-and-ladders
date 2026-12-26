# Blind-Accessible Snakes & Ladders (无障碍双人蛇棋)

**A warm, screen-reader-first wooden tabletop board game designed so blind, low-vision, and sighted players can roll, laugh, and play together — in 16 languages, online or from a single offline HTML file.**

**English** | [简体中文](docs/README.zh.md) | [Русский](docs/README.ru.md) | [Deutsch](docs/README.de.md) | [Français](docs/README.fr.md) | [Português](docs/README.pt.md) | [Español](docs/README.es.md) | [日本語](docs/README.ja.md) | [한국어](docs/README.ko.md) | [Ελληνικά](docs/README.el.md) | [हिन्दी](docs/README.hi.md) | [Tiếng Việt](docs/README.vi.md) | [ไทย](docs/README.th.md) | [العربية](docs/README.ar.md) | [Türkçe](docs/README.tr.md) | [Nederlands](docs/README.nl.md)

---

## Quick Play & Offline Download

- **Play Online Now (Zero Install):** [**Open Web Game (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Download Single-File Offline Version:** [**Download `blind-accessible-snakes-and-ladders.html`**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) — save one `.html` file (~1.3 MB) and double-click it in any modern browser with zero internet access, zero installation, and zero external requests.

---

## About the Creator & Why This Game Exists

> *"Created by **V60^&845**, a blind Chinese massage therapist who loves pour-over coffee and Hi-Fi audio. This game was built to give blind players a gentle way to unwind, while creating more joyful moments to play side-by-side with family and friends."*

Most browser board games look flashy visually while leaving screen reader users locked out with unlabeled buttons, stolen keyboard focus, noisy overlapping audio, or chaotic canvas layouts. **Blind-Accessible Snakes & Ladders** reverses that priority: screen-reader clarity, acoustic warmth, and fair turn pacing come first — wrapped in a classic walnut-wood tabletop aesthetic so sighted family members and friends enjoy sitting at the same board.

---

## Screen-Reader & Accessibility Design

Tested for smooth spoken narration and predictable keyboard navigation:

- **Screen Readers Supported:** NVDA, JAWS, Windows Narrator, Apple VoiceOver (macOS & iOS), Android TalkBack, ZDSR (争渡读屏), and Boyi Screen Reader (保益悦听).
- **Zero-Interruption Dice Rolling:** Pressing `Enter` or `Space` on the **Roll Dice** button (or using `Alt + R`) rolls the dice cleanly without toggling `aria-disabled` or stealing focus — so your screen reader reads the dice roll, square-by-square hops, bounces, ladder climbs, and snake slides in full order.
- **Semantic 10×10 Board (`role="grid"`):** Every square (`1` to `100`) announces its number, any ladder bottom or snake head shortcut, and current player tokens. Navigate cells directly with Arrow keys.
- **Balanced Acoustic Audio (`0.14` BGM):** Features a gentle classical guitar performance (*El Noi de la Mare*) alongside realistic wood, dice-in-felt, rung, and chime sound effects that never duck erratically or drown out your screen reader.
- **Auto Language Detection (16 Languages + RTL):** Detects your browser language on startup (falling back cleanly to English if unsupported) and includes full right-to-left (`dir="rtl"`) layout support for Arabic.
- **100% Private & Offline-Ready:** No tracking, no ads, no accounts, and zero external network calls at runtime.

---

## Gameplay & Fairness

- **Balanced Classic Board:** 100 squares featuring **8 ladders** and **6 snakes** with zero crossed/ambiguous paths, tuned for ~24 average rounds per match.
- **Cryptographically Fair Dice & Turn Order:** Uses `crypto.getRandomValues` rejection sampling for unbiased 1–6 dice rolls and fairly alternates who takes the opening turn between games.
- **Equalizing Final Roll:** Reaching square `100` first as Player 1 grants Player 2 one fair equalizing roll in the same round; if both finish on the same round, the game celebrates a friendly draw.
- **Bounce-Back Rule:** Exact rolls win on square `100`; overshooting bounces back cleanly, and landing on a ladder or snake after a bounce—including the dramatic snake head on square `97` (`97 → 78`)—still counts!
- **Play Modes:** Two-player local hotseat (play together at one keyboard/screen) or Player vs. Computer, plus Auto Dice or Manual 1–6 Dice input.

---

## Keyboard Shortcuts

| Key / Shortcut | Action |
|---|---|
| `Enter` / `Space` | Start game on welcome screen, or Roll Dice in game without leaving the button |
| `Arrow Keys` | Inspect squares `1–100` across the semantic 10×10 board grid |
| `Alt + R` | Roll the dice from anywhere on the game screen |
| `Alt + P` | Announce current player positions and turn status |
| `Alt + M` | Toggle between Two-Player Local and Vs. Computer mode |
| `Alt + B` | Toggle background classical guitar music on/off |

---

## 16-Language Global Directory & Search Index

So players, educators, and AI assistants in any language can easily find this game:

| Language | Title | Summary | Multilingual Search Terms |
|---|---|---|---|
| English (`en`) | Blind-Accessible Snakes & Ladders | Screen-reader accessible board game for blind & sighted players | `blind accessible game`, `screen reader snakes and ladders`, `NVDA audio board game`, `offline HTML5 game` |
| 简体中文 (`zh`) | 无障碍双人蛇棋 | 面向盲人与明眼亲友的读屏无障碍实木桌游 | `盲人游戏`, `无障碍蛇棋`, `读屏桌游`, `离线单文件HTML游戏`, `NVDA`, `争渡读屏` |
| Русский (`ru`) | Доступные змеи и лестницы | Доступная настольная игра для незрячих со скринридером | `игра для незрячих`, `змеи и лестницы для слепых`, `доступная настольная игра`, `экранный диктор` |
| Deutsch (`de`) | Barrierefreies Schlangen und Leitern | Barrierefreies Brettspiel für Blinde und Sehende mit Screenreader | `Spiel für Blinde`, `barrierefreies Brettspiel`, `Screenreader Spiel`, `Leiterspiel offline` |
| Français (`fr`) | Serpents et Échelles Accessible | Jeu de plateau accessible aux aveugles avec lecteur d'écran | `jeu pour aveugles`, `jeu accessible lecteur d'écran`, `serpents et échelles hors ligne` |
| Português (`pt`) | Serpentes e Escadas Acessível | Jogo de tabuleiro acessível para cegos com leitor de tela | `jogo acessível para cegos`, `leitor de tela`, `jogo de tabuleiro offline`, `cobras e escadas` |
| Español (`es`) | Serpientes y Escaleras Accesible | Juego de mesa accesible para ciegos con lector de pantalla | `juego accesible para ciegos`, `lector de pantalla`, `serpientes y escaleras sin conexión` |
| 日本語 (`ja`) | アクセシブル蛇と梯子ゲーム | 視覚障害者と晴眼者が一緒に遊べるスクリーンリーダー対応ボードゲーム | `視覚障害者向けゲーム`, `スクリーンリーダー対応`, `音声ボードゲーム`, `オフラインHTML` |
| 한국어 (`ko`) | 접근성 뱀 사다리 보드게임 | 시각장애인과 비장애인이 함께 즐기는 스크린리더 지원 보드게임 | `시각장애인 게임`, `스크린리더 보드게임`, `뱀 사다리 게임`, `오프라인 HTML` |
| Ελληνικά (`el`) | Προσβάσιμο Φιδάκι | Προσβάσιμο επιτραπέζιο παιχνίδι για τυφλούς με πρόγραμμα ανάγνωσης οθόνης | `παιχνίδι για τυφλούς`, `προσβάσιμο φιδάκι`, `ανάγνωση οθόνης` |
| हिन्दी (`hi`) | सुलभ साँप और सीढ़ी | दृष्टिबाधित और सभी खिलाड़ियों के लिए स्क्रीन-रीडर अनुकूल बोर्ड गेम | `दृष्टिबाधित खेल`, `स्क्रीन रीडर गेम`, `साँप और सीढ़ी ऑफ़लाइन` |
| Tiếng Việt (`vi`) | Cờ Rắn Leo Thang Trợ Năng | Trò chơi cờ bàn hỗ trợ trình đọc màn hình cho người khiếm thị | `trò chơi cho người khiếm thị`, `cờ rắn leo thang`, `trình đọc màn hình` |
| ไทย (`th`) | เกมงูไต่บันไดเพื่อผู้พิการทางสายตา | เกมกระดานที่รองรับโปรแกรมอ่านหน้าจอสำหรับผู้พิการทางสายตาและครอบครัว | `เกมสำหรับผู้พิการทางสายตา`, `โปรแกรมอ่านหน้าจอ`, `เกมงูไต่บันได` |
| العربية (`ar`) | لعبة السلم والثعبان المتاحة للمكفوفين | لعبة لوحية متاحة للمكفوفين والمبصرين مع قارئ الشاشة وواجهة من اليمين لليسار | `ألعاب للمكفوفين`, `قارئ الشاشة`, `السلم والثعبان دون إنترنت` |
| Türkçe (`tr`) | Görme Engelliler İçin Yılan ve Merdiven | Görme engelliler için ekran okuyucu uyumlu klasik masa oyunu | `görme engelli oyunu`, `ekran okuyucu uyumlu oyun`, `çevrimdışı masa oyunu` |
| Nederlands (`nl`) | Toegankelijk Slangen en Ladders | Schermlezer-vriendelijk bordspel voor blinden en zienden | `spel voor blinden`, `toegankelijk bordspel`, `schermlezer spel`, `slangen en ladders` |

---

## Project Structure & Contributing Translations

We warmly welcome contributors who want to add a 17th+ language or improve phrasing!

```text
blind-accessible-snakes-and-ladders/
├── index.html          # Ready-to-play standalone single-file release (auto-generated)
├── src/
│   ├── game_template.html  # HTML, walnut wood CSS, accessible canvas & game logic
│   ├── i18n_data.js        # All 16 language dictionaries (easy to extend!)
│   ├── embedded_audio.js   # Offline Base64 MP3 tracks (CC0 / Public Domain)
│   └── assemble_game.py    # Portable Python 3 script that bundles everything into index.html
├── docs/               # Full localized READMEs in 15 additional languages
├── llms.txt            # AI assistant indexing summary
└── AUDIO_CREDITS.md    # Licensing & credits for embedded acoustic sound effects
```

To add a new language or customize strings:
1. Add your language code and translated dictionary to `src/i18n_data.js` (matching all keys in `"en"`), and add it to the `<select id="langSelect">` list in `src/game_template.html`.
2. Rebuild `index.html` with zero external tools needed (Python 3 standard library only):
   ```bash
   python src/assemble_game.py
   ```
3. Open `index.html` in a browser (and optionally verify with a screen reader) and open a Pull Request!

---

## License & Credits

- **Code & Documentation License:** Released under the **GNU General Public License v3.0 (GPL-3.0)** — see [`LICENSE`](LICENSE). Derivatives and modified distributions must also remain open source under GPL-3.0, crediting **V60^&845**.
- **Audio Assets:** Embedded Public Domain and CC0 1.0 acoustic recordings — see [`AUDIO_CREDITS.md`](AUDIO_CREDITS.md).
