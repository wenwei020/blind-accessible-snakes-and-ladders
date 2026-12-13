# Toegankelijk Slangen en Ladders (Blind-Accessible Snakes & Ladders)

**Een warm, schermlezer-vriendelijk houten bordspel zodat blinde, slechtziende en ziende spelers samen kunnen spelen — in 16 talen, online of als één offline HTML-bestand.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português](README.pt.md) | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | **Nederlands**

---

## Online Spelen & Offline Download

- **Direct in de browser spelen:** [**Open webversie (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Download los offline bestand:** [**Download `blind-accessible-snakes-and-ladders.html`**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) (~1,3 MB, werkt zonder internet).

---

## Over de maker

> Gemaakt door **V60^&845**, een blinde Chinese massagetherapeut met liefde voor filterkoffie en Hi-Fi-audio, om blinde spelers te laten ontspannen en samen te genieten met familie en vrienden.

Heldere schermlezer-ondersteuning, warme akoestiek en eerlijke spelregels staan centraal in een klassiek notenhouten ontwerp.

---

## Toegankelijkheid & Schermlezers

- **Compatibel met:** NVDA, JAWS, Windows Verteller, VoiceOver en TalkBack.
- **Dobbelen zonder spraakonderbreking:** `Enter` of `Spatie` (`Alt + R`) gooien zonder focusverlies of `aria-disabled`-wisseling.
- **Semantisch 10×10-bord (`role="grid"`):** Pijltoetsen verkennen vakjes 1–100 met ladders, slangen en pionnen.
- **Echte akoestiek:** Klassieke gitaar (*El Noi de la Mare*, constant zacht volume `0.14`) en realistische houtgeluiden.
- **16 talen (automatische detectie en Arabisch RTL).**

---

## Eerlijke Spelregels

- **8 ladders en 6 slangen** zonder kruisingen (~21 rondes gemiddeld).
- **Eerlijke dobbelsteen (`crypto.getRandomValues`)** en afwisselende startspeler.
- **Gelijkmakende laatste worp:** Haalt speler 1 eerst 100, dan krijgt speler 2 nog één eerlijke kans in dezelfde ronde.
- **Precies op 100 finishen** of terugkaatsen.
- **2 spelers lokaal of tegen de computer**, automatische of handmatige worp 1–6.

---

## Sneltoetsen

| Toets | Actie |
|---|---|
| `Enter` / `Spatie` | Starten of gooien zonder focus te verliezen |
| `Pijltoetsen` | Vakjes 1–100 verkennen |
| `Alt + R` | Overal dobbelsteen gooien |
| `Alt + P` | Huidige posities voorlezen |
| `Alt + M` | Spelmodus wisselen (2 spelers / Computer) |
| `Alt + B` | Achtergrondmuziek aan/uit |

---

## Bijdragen & Bouwen

Voeg een taal toe aan `src/i18n_data.js` en `src/game_template.html` en voer uit:

```bash
python src/assemble_game.py
```

---

## Licentie & Audiocredits

Uitgebracht onder **GNU GPL-3.0** ([`../LICENSE`](../LICENSE)), maker **V60^&845**. CC0-geluidsbronnen staan in [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md).
