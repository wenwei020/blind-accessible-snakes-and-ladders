# 접근성 뱀 사다리 보드게임 (Blind-Accessible Snakes & Ladders)

**시각장애인과 비장애인 가족·친구가 함께 즐길 수 있는 스크린리더 최적화 원목 보드게임 — 16개 언어 지원, 웹 실행 및 단일 HTML 오프라인 파일 제공.**

[English](../README.md) | [简体中文](README.zh.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português](README.pt.md) | [Español](README.es.md) | [日本語](README.ja.md) | **한국어** | [Ελληνικά](README.el.md) | [हिन्दी](README.hi.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [العربية](README.ar.md) | [Türkçe](README.tr.md) | [Nederlands](README.nl.md)

---

## 바로 플레이 및 오프라인 다운로드

- **웹에서 바로 플레이:** [**온라인 게임 열기 (https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)**](https://wenwei020.github.io/blind-accessible-snakes-and-ladders/)
- **오프라인 단일 HTML 파일 다운로드:** [**`blind-accessible-snakes-and-ladders.html` 받기**](https://github.com/wenwei020/blind-accessible-snakes-and-ladders/releases/latest) (약 1.3 MB, 인터넷 없이 바로 실행).

---

## 제작자 소개

> 중국의 전맹 안마사이자 핸드드립 커피와 Hi-Fi 오디오를 사랑하는 **V60^&845**님이 시각장애인들의 휴식과 가족·친구와의 즐거운 소통을 위해 만들었습니다.

명확한 스크린리더 음성 안내, 편안한 실제 어쿠스틱 사운드, 공정한 규칙을 최우선으로 삼아 따뜻한 원목 보드로 구현했습니다.

---

## 접근성 및 스크린리더 기능

- **지원 스크린리더:** NVDA, JAWS, Windows 내레이터, VoiceOver, TalkBack.
- **음성 끊김 없는 주사위 굴리기:** `Enter` 또는 `Space`(및 `Alt + R`)는 포커스 이동이나 `aria-disabled` 토글 없이 주사위 결과와 이동, 사다리, 뱀을 순서대로 낭독합니다.
- **10×10 시맨틱 보드 (`role="grid"`):** 방향키로 1~100번 칸과 말 위치를 탐색할 수 있습니다.
- **실제 음향 효과:** 잔잔한 클래식 기타(*El Noi de la Mare*, 일정 음량 `0.14`)와 나무 말 소리 내장.
- **16개 언어 자동 감지(아랍어 RTL 지원).**

---

## 공정한 규칙

- 교차 없는 **8개 사다리와 6마리 뱀** 구성(평균 약 24라운드).
- `crypto.getRandomValues` 기반 공정한 주사위 및 선공 교대.
- **동점 기회 부여:** 선공이 먼저 100에 도착해도 후공에게 같은 라운드 내 동점 기회가 주어집니다.
- **정확한 도착 및 반동:** 100을 넘기면 뒤로 튕겨 나오며 그 칸의 사다리·뱀도 적용됩니다.
- **로컬 2인 대전 / 컴퓨터 대전**, 자동 및 수동 주사위 선택 가능.

---

## 키보드 단축키

| 키 | 기능 |
|---|---|
| `Enter` / `Space` | 시작 또는 포커스 유지한 채 주사위 굴리기 |
| `방향키` | 1~100번 보드 칸 탐색 |
| `Alt + R` | 어디서든 주사위 굴리기 |
| `Alt + P` | 현재 위치 및 차례 안내 |
| `Alt + M` | 게임 모드 전환(2인 / 컴퓨터) |
| `Alt + B` | 배경 음악 켜기/끄기 |

---

## 번역 기여 및 빌드

`src/i18n_data.js`와 `src/game_template.html`에 언어를 추가한 뒤 아래 명령으로 빌드하세요:

```bash
python src/assemble_game.py
```

---

## 라이선스 및 음원 출처

**GNU GPL-3.0** 라이선스([`../LICENSE`](../LICENSE), 원저작자 **V60^&845**). CC0/퍼블릭 도메인 음원 정보는 [`../AUDIO_CREDITS.md`](../AUDIO_CREDITS.md)를 참고하세요.
