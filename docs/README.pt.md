# Serpentes e Escadas Acessível (Blind-Accessible Snakes & Ladders)

**Um clássico jogo de tabuleiro em madeira feito para leitores de tela, unindo jogadores cegos, com baixa visão e videntes — 16 idiomas, online ou em arquivo HTML único offline.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Português** | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | [Nederlands](README.nl.md)

---

## Jogar Online e Download Offline

- **Jogar agora no navegador:** [**Abrir versão web (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Baixar arquivo único offline:** [**Baixar `blind-accessible-snakes-and-ladders.html`**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) — ~1,3 MB, sem internet nem instalação.

---

## Sobre o Autor

> Criado por **V60^&845**, massoterapeuta chinês cego apaixonado por café coado e áudio Hi-Fi, para oferecer momentos leves e divertidos com familiares e amigos.

Priorizamos narração limpa no leitor de tela, som acústico acolhedor e partidas justas com visual clássico de nogueira.

---

## Acessibilidade e Leitores de Tela

- **Compatível:** NVDA, JAWS, Narrador, VoiceOver (macOS/iOS) e TalkBack.
- **Sem interrupções na fala:** `Enter` ou `Espaço` (e `Alt + R`) rolam o dado mantendo o foco intacto.
- **Tabuleiro semântico 10×10 (`role="grid"`):** Setas navegam pelas casas 1–100 anunciando escadas, cobras e pinos.
- **Áudio real:** Violão clássico (*El Noi de la Mare*, volume constante `0.14`) e efeitos realistas de madeira.
- **16 idiomas (detecção automática + suporte RTL para árabe).**

---

## Regras e Equilíbrio

- **8 escadas e 6 cobras** sem cruzamentos (~21 rodadas em média).
- **Dado criptograficamente justo (`crypto.getRandomValues`)** e alternância do jogador inicial.
- **Jogada igualadora:** Quem joga em segundo ganha uma chance de empate na mesma rodada se o primeiro chegar a 100.
- **Chegada exata e rebote:** Passar de 100 faz voltar as casas extras; escadas e cobras ali continuam valendo.
- **2 jogadores locais ou contra o computador**, com dado automático ou manual 1–6.

---

## Atalhos de Teclado

| Tecla | Ação |
|---|---|
| `Enter` / `Espaço` | Iniciar ou rolar o dado sem perder o foco |
| `Setas` | Explorar as casas de 1 a 100 |
| `Alt + R` | Rolar o dado de qualquer lugar |
| `Alt + P` | Ouvir posições atuais e turno |
| `Alt + M` | Alternar modo (2 jogadores / Computador) |
| `Alt + B` | Ligar ou desligar a música |

---

## Contribuir com Traduções

Adicione novos idiomas em `src/i18n_data.js` e `src/game_template.html` e execute:

```bash
python src/assemble_game.py
```

---

## Licença e Créditos

Licença **GNU GPL-3.0** ([`../LICENSE`](../LICENSE)), autor **V60^&845**. Áudios CC0 / Domínio Público em [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md).
