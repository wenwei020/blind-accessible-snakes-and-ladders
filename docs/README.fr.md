# Serpents et Échelles Accessible (Blind-Accessible Snakes & Ladders)

**Un jeu de plateau en bois pensé d'abord pour les lecteurs d'écran, réunissant joueurs aveugles, malvoyants et voyants — 16 langues, en ligne ou en fichier HTML hors ligne.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | **Français** | [Português](README.pt.md) | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | [Nederlands](README.nl.md)

---

## Jouer en ligne & Téléchargement hors ligne

- **Jouer immédiatement en ligne :** [**Ouvrir le jeu web (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Télécharger le fichier unique hors ligne :** [**Télécharger `blind-accessible-snakes-and-ladders.html`**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) — ~1,3 Mo, sans installation ni connexion.

---

## À propos de l'auteur

> Créé par **V60^&845**, masseur-thérapeute aveugle chinois passionné de café filtre et d'audio Hi-Fi, pour offrir détente et moments de partage avec la famille et les amis.

La clarté vocale, des bruitages acoustiques chaleureux et l'équité des tours priment, dans une esthétique classique en bois de noyer.

---

## Accessibilité & Lecteurs d'écran

- **Compatible :** NVDA, JAWS, Narrateur Windows, VoiceOver (macOS/iOS) et TalkBack.
- **Lancer sans coupure vocale :** `Entrée` ou `Espace` (et `Alt + R`) lancent le dé sans déplacer le focus ni modifier `aria-disabled`.
- **Grille sémantique 10×10 (`role="grid"`) :** Les flèches parcourent les cases 1 à 100 avec échelles, serpents et pions.
- **Audio réel :** Guitare classique (*El Noi de la Mare*, volume doux constant `0.14`) et effets de bois/dé réalistes.
- **16 langues (détection auto + arabe RTL).**

---

## Règles & Équité

- **8 échelles et 6 serpents** sans croisement (~21 manches en moyenne).
- **Dé équitable (`crypto.getRandomValues`)** et alternance du premier joueur.
- **Lancer égalisateur :** Si le premier joueur atteint 100, le second dispose d'un ultime tour dans la même manche.
- **Rebond à 100 :** Un dépassement fait reculer d'autant, où échelles et serpents restent actifs.
- **2 joueurs sur place ou contre l'ordinateur**, avec mode dé auto ou manuel.

---

## Raccourcis clavier

| Touche | Action |
|---|---|
| `Entrée` / `Espace` | Commencer la partie ou lancer le dé |
| `Flèches` | Explorer les cases 1 à 100 |
| `Alt + R` | Lancer le dé depuis n'importe où |
| `Alt + P` | Annoncer les positions actuelles |
| `Alt + M` | Changer de mode (2 joueurs / Ordinateur) |
| `Alt + B` | Activer ou couper la musique |

---

## Contribuer & Compiler

Ajoutez une langue dans `src/i18n_data.js` et `src/game_template.html`, puis recompilez :

```bash
python src/assemble_game.py
```

---

## Licence & Crédits audio

Sous licence **GNU GPL-3.0** ([`../LICENSE`](../LICENSE)), auteur **V60^&845**. Crédits audio CC0 / domaine public dans [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md).
