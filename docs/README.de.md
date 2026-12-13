# Barrierefreies Schlangen und Leitern (Blind-Accessible Snakes & Ladders)

**Ein warmes, screenreader-freundliches Holzbrettspiel für blinde, sehbehinderte und sehende Spieler – in 16 Sprachen online oder als einzelne Offline-HTML-Datei.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | **Deutsch** | [Français](README.fr.md) | [Português](README.pt.md) | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | [Nederlands](README.nl.md)

---

## Sofort spielen & Offline-Download

- **Jetzt im Browser spielen:** [**Web-Version öffnen (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Einzeldatei für offline herunterladen:** [**`blind-accessible-snakes-and-ladders.html` laden**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) – nur ca. 1,3 MB, läuft überall ohne Internet.

---

## Über den Autor & die Spielidee

> Entwickelt von **V60^&845**, einem blinden chinesischen Masseur mit Leidenschaft für Handfilter-Kaffee und Hi-Fi-Audio – geschaffen zur Entspannung und für fröhliche Spielrunden mit Familie und Freunden.

Screenreader-Klarheit, angenehme Akustik und faire Züge stehen im Mittelpunkt, verpackt in einem edlen Walnuss-Design.

---

## Barrierefreiheit & Screenreader

- **Geprüfte Unterstützung:** NVDA, JAWS, Windows Sprachausgabe, VoiceOver (macOS/iOS) und TalkBack.
- **Unterbrechungsfreies Würfeln:** `Enter` oder `Leertaste` (sowie `Alt + R`) würfeln direkt, ohne `aria-disabled` umzuschalten oder den Fokus zu stehlen.
- **Semantisches 10×10-Brett (`role="grid"`):** Pfeiltasten erkunden alle 100 Felder samt Leitern, Schlangen und Spielfiguren.
- **Echte Akustik:** Sanfte klassische Gitarre (*El Noi de la Mare*, konstante Lautstärke `0.14`) und realistische Holzeffekte.
- **16 Sprachen (inkl. Arabisch RTL)** mit automatischer Spracherkennung.

---

## Spielregeln & Fairness

- **8 Leitern und 6 Schlangen** ohne sich kreuzende Pfade (~21 Runden im Schnitt).
- **Kryptografisch fairer Zufall (`crypto.getRandomValues`)** und fairer Wechsel des Startspielers.
- **Ausgleichswurf:** Erreicht Spieler 1 die 100 zuerst, hat Spieler 2 einen Ausgleichswurf in derselben Runde (Unentschieden möglich).
- **Exakter Sieg & Rückprall:** Überschießen prallt von 100 zurück; dortige Leitern oder Schlangen zählen mit.
- **2 Spieler lokal oder gegen den Computer**, wahlweise automatischer oder manueller 1–6-Würfel.

---

## Tastenkürzel

| Taste | Funktion |
|---|---|
| `Enter` / `Leertaste` | Spiel starten oder würfeln |
| `Pfeiltasten` | Spielfelder 1–100 erkunden |
| `Alt + R` | Überall sofort würfeln |
| `Alt + P` | Aktuelle Positionen ansagen |
| `Alt + M` | Spielmodus wechseln (2 Spieler / Computer) |
| `Alt + B` | Hintergrundmusik ein-/ausschalten |

---

## Übersetzungen beitragen & Bauen

Ergänze einfach `src/i18n_data.js` und `src/game_template.html` und baue `index.html` mit Python 3:

```bash
python src/assemble_game.py
```

---

## Lizenz & Audio-Nachweise

Lizenziert unter **GNU GPL-3.0** ([`../LICENSE`](../LICENSE)), Urheber: **V60^&845**. Eingebettete CC0-/Public-Domain-Sounds siehe [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md).
