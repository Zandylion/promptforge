#!/usr/bin/env python3
"""Music project generator: analyze lyrics and produce a full production plan."""

import sys
import anthropic


def generate_music_plan(lyrics: str, style: str, theme: str) -> None:
    client = anthropic.Anthropic()

    system = (
        "You are a seasoned music producer and arranger with deep expertise across hip-hop, "
        "soul, jazz, and experimental genres. Given lyrics, a sonic style, and a thematic direction, "
        "you produce a comprehensive, actionable music production plan. Your output should include:\n\n"
        "1. **Track Overview** — mood, tempo range (BPM), key/mode, time signature\n"
        "2. **Beat & Drum Architecture** — kick pattern, snare placement, hi-hat feel, percussion layers\n"
        "3. **Harmonic Foundation** — chord progression (with Roman numerals and note names), voicings, "
        "bass line approach\n"
        "4. **Melodic Elements** — vocal melody notes/contour, counter-melodies, hooks\n"
        "5. **Instrumentation & Texture** — specific instruments, how they enter/exit, sonic layering\n"
        "6. **Sample & Sound Design Direction** — texture samples, atmosphere, recommended sound palette\n"
        "7. **Song Structure** — intro, verse, chorus/hook, bridge, outro with bar counts\n"
        "8. **Mixing & Production Notes** — reverb/delay character, EQ approach, key FX\n"
        "9. **Reference Tracks** — 3-5 real songs that capture this energy\n\n"
        "Be specific, creative, and technically grounded. Match every detail to the style and theme."
    )

    prompt = (
        f"Style: {style}\n"
        f"Theme: {theme}\n\n"
        f"Lyrics:\n{lyrics}\n\n"
        "Generate the full music production plan for these lyrics."
    )

    print(f"\n{'='*60}")
    print(f"  MUSIC PRODUCTION PLAN")
    print(f"  Style: {style}  |  Theme: {theme}")
    print(f"{'='*60}\n")

    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=4096,
        thinking={"type": "adaptive"},
        system=system,
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

    print(f"\n\n{'='*60}\n")


def main():
    if len(sys.argv) < 4:
        print("Usage: python music_project.py \"<lyrics>\" \"<style>\" \"<theme>\"")
        sys.exit(1)

    lyrics = sys.argv[1].strip().rstrip("-/")
    style = sys.argv[2]
    theme = sys.argv[3]

    generate_music_plan(lyrics, style, theme)


if __name__ == "__main__":
    main()
