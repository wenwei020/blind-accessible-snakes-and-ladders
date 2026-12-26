# Görme Engelliler İçin Erişilebilir Yılan ve Merdiven

**Görme engelli ve gören oyuncuların birlikte keyifle oynayabileceği ekran okuyucu dostu klasik ahşap masa oyunu — 16 dilde çevrimiçi veya tek HTML dosyasıyla çevrimdışı.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português](README.pt.md) | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | **Türkçe** | [Nederlands](README.nl.md)

---

## Çevrimiçi Oyna & Çevrimdışı İndir

- **Tarayıcıda hemen oyna:** [**Web sürümünü aç (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Tek dosya çevrimdışı sürümü indir:** [**`blind-accessible-snakes-and-ladders.html` İndir**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) (~1,3 MB, internetsiz çalışır).

---

## Yapımcı Hakkında

> Filtre kahve ve Hi-Fi ses tutkunu görme engelli Çinli masaj terapisti **V60^&845** tarafından, görme engelli oyuncuların rahatlaması ve ailesiyle keyifli vakit geçirmesi için hazırlandı.

Net ekran okuyucu seslendirmesi, gerçekçi akustik efektler ve adil kurallar ön plandadır.

---

## Erişilebilirlik & Ekran Okuyucu Desteği

- **Uyumlu:** NVDA, JAWS, Windows Ekran Okuyucusu, VoiceOver ve TalkBack.
- **Ses kesintisi olmadan zar atma:** `Enter` veya `Boşluk` (`Alt + R`) odağı çalmadan zar atar.
- **Anlamsal 10×10 ızgara (`role="grid"`):** Ok tuşlarıyla 1–100 karelerini inceleyin.
- **Gerçek akustik sesler:** Klasik gitar (*El Noi de la Mare*, sabit `0.14` seviyesi) ve doğal ahşap sesleri.
- **16 dil (otomatik algılama ve Arapça RTL desteği).**

---

## Adil Oyun Kuralları

- Çakışmasız **8 merdiven ve 6 yılan** (~24 tur ortalama).
- `crypto.getRandomValues` ile adil zar ve değişen ilk hamle hakkı.
- **Eşitleme zarı:** İlk başlayan 100'e ulaşırsa ikinci oyuncuya aynı turda beraberlik hakkı verilir.
- **100'de tam bitiş ve geri sekme.**
- **2 kişilik yerel veya bilgisayara karşı mod**, otomatik/manuel zar.

---

## Klavye Kısayolları

| Tuş | İşlev |
|---|---|
| `Enter` / `Boşluk` | Başlat veya odak kaybetmeden zar at |
| `Ok Tuşları` | 1–100 karelerini gez |
| `Alt + R` | Her yerden zar at |
| `Alt + P` | Konumları ve sırayı oku |
| `Alt + M` | Mod değiştir (2 Oyuncu / Bilgisayar) |
| `Alt + B` | Müziği aç/kapat |

---

## Katkıda Bulun & Derle

`src/i18n_data.js` ve `src/game_template.html` dosyalarına dil ekleyip çalıştırın:

```bash
python src/assemble_game.py
```

---

## Lisans & Ses Kaynakları

**GNU GPL-3.0** lisansı ([`../LICENSE`](../LICENSE)), yapımcı **V60^&845**. CC0 ses kaynakları için [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md).
