# Serpientes y Escaleras Accesible (Blind-Accessible Snakes & Ladders)

**Un clásico juego de mesa en madera diseñado para lectores de pantalla, para que personas ciegas y videntes jueguen juntas — 16 idiomas, en línea o en un único archivo HTML sin conexión.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português](README.pt.md) | **Español** | [日本語](README.ja.md) | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | [Nederlands](README.nl.md)

---

## Jugar en línea y Descarga sin conexión

- **Jugar ahora en la web:** [**Abrir versión web (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Descargar archivo único offline:** [**Descargar `blind-accessible-snakes-and-ladders.html`**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) — ~1,3 MB, sin internet ni instalación.

---

## Sobre el autor

> Creado por **V60^&845**, masoterapeuta ciego chino amante del café de filtro y el audio Hi-Fi, pensado para relajarse y disfrutar en familia y con amigos.

La claridad del lector de pantalla, la calidez acústica y las reglas justas van primero, sobre un tablero clásico de madera de nogal.

---

## Accesibilidad y Lectores de pantalla

- **Compatible con:** NVDA, JAWS, Narrador de Windows, VoiceOver y TalkBack.
- **Tiradas sin cortes de voz:** `Enter` o `Espacio` (y `Alt + R`) lanzan el dado sin robar el foco ni alternar `aria-disabled`.
- **Tablero semántico 10×10 (`role="grid"`):** Las flechas recorren las casillas 1–100 indicando escaleras, serpientes y fichas.
- **Audio acústico real:** Guitarra clásica (*El Noi de la Mare*, volumen constante `0.14`) y efectos realistas de madera.
- **16 idiomas (detección automática y árabe RTL).**

---

## Reglas y Equidad

- **8 escaleras y 6 serpientes** sin cruces (~21 rondas de media).
- **Dado justo (`crypto.getRandomValues`)** y alternancia equitativa del primer turno.
- **Tiro igualador:** Si el primer jugador llega a 100, el segundo conserva un tiro en la misma ronda para empatar.
- **Meta exacta y rebote:** Al pasar de 100 rebotas hacia atrás y siguen contando escaleras y serpientes.
- **2 jugadores locales o contra la máquina**, en modo automático o manual 1–6.

---

## Atajos de teclado

| Tecla | Acción |
|---|---|
| `Enter` / `Espacio` | Empezar o tirar el dado sin perder el foco |
| `Flechas` | Explorar las casillas 1 a 100 |
| `Alt + R` | Tirar el dado desde cualquier lugar |
| `Alt + P` | Anunciar posiciones y turno actual |
| `Alt + M` | Cambiar modo (2 jugadores / Máquina) |
| `Alt + B` | Activar o silenciar la música |

---

## Contribuir y Compilar

Añade un idioma en `src/i18n_data.js` y `src/game_template.html` y compila con:

```bash
python src/assemble_game.py
```

---

## Licencia y Créditos

Bajo licencia **GNU GPL-3.0** ([`../LICENSE`](../LICENSE)), autor **V60^&845**. Créditos de audio CC0 / dominio público en [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md).
