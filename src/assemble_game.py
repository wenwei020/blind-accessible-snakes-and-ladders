"""Portable single-file HTML builder for Blind-Accessible Snakes & Ladders."""

import argparse
from pathlib import Path


def assemble(output_path: Path) -> Path:
    src_dir = Path(__file__).resolve().parent
    template_path = src_dir / "game_template.html"
    audio_path = src_dir / "embedded_audio.js"
    i18n_path = src_dir / "i18n_data.js"

    html = template_path.read_text(encoding="utf-8")
    audio_js = audio_path.read_text(encoding="utf-8").strip()
    i18n_js = i18n_path.read_text(encoding="utf-8").strip()

    p_audio = "/*__EMBEDDED_AUDIO_PLACEHOLDER__*/"
    p_i18n = "/*__I18N_DATA_PLACEHOLDER__*/"

    if p_audio not in html:
        raise RuntimeError(f"Audio placeholder not found in {template_path}")
    if p_i18n not in html:
        raise RuntimeError(f"I18N placeholder not found in {template_path}")

    final_html = html.replace(p_audio, audio_js, 1).replace(p_i18n, i18n_js, 1)
    if p_audio in final_html or p_i18n in final_html:
        raise RuntimeError("Unexpected remaining placeholder after assembly")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(final_html, encoding="utf-8", newline="\n")
    size = output_path.stat().st_size
    print(f"Successfully wrote {output_path}: {size} bytes ({size / 1024 / 1024:.2f} MB)")
    return output_path


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Build standalone single-file HTML for Blind-Accessible Snakes & Ladders.")
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=repo_root / "index.html",
        help="Output HTML path (defaults to ../index.html)",
    )
    args = parser.parse_args()
    assemble(args.output.resolve())


if __name__ == "__main__":
    main()
