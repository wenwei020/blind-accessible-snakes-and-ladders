# Cờ Rắn Leo Thang Trợ Năng (Blind-Accessible Snakes & Ladders)

**Trò chơi cờ gỗ kinh điển tối ưu cho trình đọc màn hình, giúp người khiếm thị và người thân cùng vui chơi — 16 ngôn ngữ, chơi trực tuyến hoặc tải 1 tệp HTML ngoại tuyến.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português](README.pt.md) | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | **Tiếng Việt** | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | [Nederlands](README.nl.md)

---

## Chơi trực tuyến & Tải bản ngoại tuyến

- **Chơi ngay trên web:** [**Mở bản trực tuyến (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **Tải tệp HTML ngoại tuyến duy nhất:** [**Tải `blind-accessible-snakes-and-ladders.html`**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) (~1,3 MB, không cần mạng).

---

## Về tác giả

> Sáng tác bởi **V60^&845**, bác sĩ xoa bóp khiếm thị người Trung Quốc yêu thích cà phê pour-over và âm thanh Hi-Fi, với mong muốn giúp người khiếm thị thư giãn và có thêm nhiều phút giây gắn kết cùng gia đình, bạn bè.

Trò chơi ưu tiên âm thanh mộc mạc dễ nghe, đọc màn hình rành mạch và luật chơi công bằng.

---

## Hỗ trợ trợ năng & Trình đọc màn hình

- **Tương thích:** NVDA, JAWS, Narrator, VoiceOver và TalkBack.
- **Không ngắt giọng đọc:** `Enter` hoặc `Space` (`Alt + R`) tung xúc xắc mà không làm mất tiêu điểm.
- **Lưới 10×10 chuẩn ngữ nghĩa (`role="grid"`):** Dùng phím mũi tên duyệt từng ô 1–100.
- **Âm thanh chân thực:** Nhạc guitar cổ điển (*El Noi de la Mare*, âm lượng ổn định `0.14`) cùng tiếng gỗ va chạm êm dịu.
- **Tự nhận diện 16 ngôn ngữ (gồm RTL tiếng Ả Rập).**

---

## Luật chơi công bằng

- **8 thang và 6 rắn** bố trí cân đối (~21 lượt trung bình).
- **Xúc xắc ngẫu nhiên công bằng (`crypto.getRandomValues`)** và luân phiên lượt đi đầu.
- **Lượt gỡ hòa công bằng:** Khi người đi trước tới 100, người đi sau còn một lượt gỡ trong cùng vòng.
- **Đúng ô 100 mới thắng:** Vượt quá sẽ dội ngược lại.
- **2 người chơi cùng máy hoặc đấu với máy**, có chế độ tự động hoặc nhập tay 1–6.

---

## Phím tắt

| Phím | Chức năng |
|---|---|
| `Enter` / `Space` | Bắt đầu hoặc tung xúc xắc |
| `Phím mũi tên` | Xem các ô từ 1 đến 100 |
| `Alt + R` | Tung xúc xắc mọi lúc |
| `Alt + P` | Đọc vị trí hiện tại |
| `Alt + M` | Đổi chế độ (2 người / Máy) |
| `Alt + B` | Bật/tắt nhạc nền |

---

## Đóng góp bản dịch

Thêm ngôn ngữ vào `src/i18n_data.js` và `src/game_template.html` rồi chạy:

```bash
python src/assemble_game.py
```

---

## Giấy phép

Phát hành theo **GNU GPL-3.0** ([`../LICENSE`](../LICENSE)), tác giả **V60^&845**. Nguồn âm thanh CC0 xem tại [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md).
