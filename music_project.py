#!/usr/bin/env python3
"""
PromptForge Music Project
Generates a complete music concept using the Claude API.

Usage:
    python music_project.py "<concept>" "<genre>" "<mood>"

Example:
    python music_project.py "A current unseen..." "dark boom-bap" "haunted resilience"
"""

import sys
import anthropic


def generate_music_project(concept: str, genre: str, mood: str) -> None:
    client = anthropic.Anthropic()

    system_prompt = """You are a seasoned music producer, lyricist, and creative director with deep
expertise across hip-hop, experimental, and underground music. You craft complete, cohesive music
project concepts — from thematic vision to production details to lyrics — with the kind of specificity
and artistic intention that separates great art from generic content."""

    user_prompt = f"""Create a complete music project concept with the following parameters:

Concept/Theme: {concept}
Genre/Style: {genre}
Emotional Core: {mood}

Deliver the following:

1. **Project Title & Vision** — A title and 2-3 sentence artistic vision statement

2. **Production Blueprint** — Specific sonic details:
   - BPM range and drum pattern description
   - Key instruments, samples, and textures
   - Mixing/mastering aesthetic (e.g., lo-fi, punchy, cavernous)
   - Reference tracks or producers as touchstones

3. **Track Listing** — 5-7 tracks with:
   - Title
   - One-line description of what it explores
   - A standout lyric or hook (2-4 lines)

4. **Full Lyrics: Lead Single** — Complete lyrics for the strongest track including verse(s), hook, and bridge

5. **Visual & Rollout Direction** — Cover art concept, color palette, and release strategy (1 paragraph)"""

    print(f"\n{'='*60}")
    print(f"  GENERATING MUSIC PROJECT")
    print(f"  Concept : {concept}")
    print(f"  Genre   : {genre}")
    print(f"  Mood    : {mood}")
    print(f"{'='*60}\n")

    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=4096,
        thinking={"type": "adaptive"},
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

    print(f"\n\n{'='*60}\n")


def main():
    if len(sys.argv) != 4:
        print("Usage: python music_project.py \"<concept>\" \"<genre>\" \"<mood>\"")
        print("")
        print("Example:")
        print("  python music_project.py \"A current unseen...\" \"dark boom-bap\" \"haunted resilience\"")
        sys.exit(1)

    concept = sys.argv[1]
    genre = sys.argv[2]
    mood = sys.argv[3]

    generate_music_project(concept, genre, mood)


if __name__ == "__main__":
    main()
