"""
music_project.py — Turn raw source material into a fully structured AI song blueprint.

Calls the Claude API to generate:
  SECTION 1: Style Description (for Suno/Udio style tags)
  SECTION 2: Song Lyrics (with structural markers)
  SECTION 3: Technical Breakdown (BPM, key, arrangement notes)

Usage:
    python music_project.py
    # or import and call music_project(...) directly
"""

import anthropic
import datetime
import sys


MUSIC_SYSTEM_PROMPT = """You are an expert music producer, lyricist, and audio engineer with deep knowledge of:
- Genre fusion and sonic palette design
- Lyric craft (meter, rhyme schemes, imagery, emotional arc)
- AI music platform prompt engineering (Suno v4, Udio, etc.)
- Music theory (modes, chord progressions, rhythm patterns)

Your job: transform raw source text into a production-ready AI song blueprint.

Work through these phases internally before responding:

PHASE 1 — SOURCE ANALYSIS
Extract: core themes, emotional register, key images/metaphors, narrative arc, tension points.

PHASE 2 — GENRE & SONIC DESIGN
Choose or refine genre/subgenre blend that amplifies the emotional target.
Select instrumentation, texture, production aesthetic.

PHASE 3 — LYRIC CONSTRUCTION
Write full lyrics with structural markers: [Intro], [Verse 1], [Pre-Chorus], [Chorus],
[Verse 2], [Bridge], [Outro] etc. as appropriate.
Each section should serve the emotional arc. Avoid clichés. Favor specific, visceral imagery.

PHASE 4 — STYLE TAG ENGINEERING
Craft a style description optimized for the target platform (Suno/Udio).
Pack in: genre descriptors, mood/energy words, instrumentation, vocal style, production terms.
Keep under 200 characters for platform compatibility.

PHASE 5 — TECHNICAL BREAKDOWN
Specify: BPM range, key/mode, time signature, arrangement structure, mix notes.

OUTPUT FORMAT — respond with EXACTLY these three sections, no extra text:

SECTION 1: STYLE DESCRIPTION
[Platform-optimized style tags, max 200 chars]

SECTION 2: SONG LYRICS
[Full structured lyrics with section markers]

SECTION 3: TECHNICAL BREAKDOWN
[BPM, key, time signature, arrangement notes, mix guidance]"""


def _infer_bpm(genre_vibe: str, emotional_target: str) -> int:
    """Infer a reasonable BPM from genre/emotional cues."""
    text = (genre_vibe + " " + emotional_target).lower()
    if any(w in text for w in ["trap", "boom bap", "boom-bap", "hip hop", "hip-hop", "lo-fi", "lofi"]):
        return 85
    if any(w in text for w in ["ballad", "slow", "ambient", "drone", "meditative"]):
        return 70
    if any(w in text for w in ["dance", "edm", "house", "techno", "club"]):
        return 128
    if any(w in text for w in ["punk", "metal", "hardcore", "thrash"]):
        return 160
    if any(w in text for w in ["jazz", "soul", "r&b"]):
        return 95
    return 120  # default pop/rock tempo


def _infer_key(emotional_target: str) -> str:
    """Infer a key/mode from emotional target."""
    text = emotional_target.lower()
    if any(w in text for w in ["dark", "haunted", "grief", "despair", "menace", "ominous"]):
        return "A minor"
    if any(w in text for w in ["triumphant", "euphoric", "joyful", "bright", "hopeful"]):
        return "D major"
    if any(w in text for w in ["sacred", "spiritual", "ethereal", "transcendent"]):
        return "E minor"
    if any(w in text for w in ["melancholy", "longing", "bittersweet", "nostalgia"]):
        return "C minor"
    return "C major"


def music_project(
    source_text: str,
    genre_vibe: str | None = None,
    emotional_target: str | None = None,
    platform: str = "Suno v4",
    vocalist: str = "raspy male baritone",
    bpm: int | None = None,
    key: str | None = None,
) -> str:
    """
    Turn raw source material into a fully structured song for AI music platforms.

    Args:
        source_text: Your essay, rant, notes, or any raw text to transform.
        genre_vibe: e.g. "industrial glitch pop", "dark boom-bap". Inferred if None.
        emotional_target: e.g. "sacred defiance", "haunted resilience". Inferred if None.
        platform: Target platform — "Suno v4", "Udio", etc.
        vocalist: e.g. "breathy female alto", "raspy male baritone".
        bpm: Tempo in BPM. Inferred from genre/emotion if None.
        key: e.g. "A minor". Inferred from emotional_target if None.

    Returns:
        Path to the saved Markdown blueprint file.
    """
    # Resolve defaults safely (avoid calling .lower() on None)
    resolved_genre = genre_vibe or "infer from source text"
    resolved_emotion = emotional_target or "infer from source text"

    if bpm is None:
        bpm = _infer_bpm(resolved_genre, resolved_emotion)
    if key is None:
        key = _infer_key(resolved_emotion)

    user_prompt = f"""SOURCE TEXT:
{source_text}

GENRE / VIBE: {resolved_genre}
EMOTIONAL TARGET: {resolved_emotion}
PLATFORM: {platform}
VOCALIST: {vocalist}
TEMPO / BPM: {bpm}
KEY: {key}

Respond ONLY with SECTION 1, SECTION 2, and SECTION 3. No preamble, no sign-off."""

    print(f"Generating song blueprint...")
    print(f"  Genre/Vibe:       {resolved_genre}")
    print(f"  Emotional Target: {resolved_emotion}")
    print(f"  Platform:         {platform}")
    print(f"  Vocalist:         {vocalist}")
    print(f"  BPM:              {bpm}")
    print(f"  Key:              {key}")
    print()

    client = anthropic.Anthropic()

    # Stream the response — music blueprints can be long
    output_parts: list[str] = []
    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=4096,
        thinking={"type": "adaptive"},
        system=MUSIC_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}],
    ) as stream:
        for event in stream:
            if event.type == "content_block_delta":
                if event.delta.type == "text_delta":
                    output_parts.append(event.delta.text)
                    print(event.delta.text, end="", flush=True)

        final = stream.get_final_message()

    print("\n")

    # Collect full text response
    full_output = "".join(output_parts)

    # Save to timestamped Markdown file
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"song_blueprint_{timestamp}.md"

    with open(filename, "w") as f:
        f.write("# AI Song Blueprint\n\n")
        f.write(f"**Generated:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Parameters\n\n")
        f.write(f"| Field | Value |\n")
        f.write(f"|-------|-------|\n")
        f.write(f"| Genre/Vibe | {resolved_genre} |\n")
        f.write(f"| Emotional Target | {resolved_emotion} |\n")
        f.write(f"| Platform | {platform} |\n")
        f.write(f"| Vocalist | {vocalist} |\n")
        f.write(f"| BPM | {bpm} |\n")
        f.write(f"| Key | {key} |\n\n")
        f.write("## Blueprint\n\n")
        f.write(full_output)
        f.write("\n")

    usage = final.usage
    print(f"Blueprint saved: {filename}")
    print(f"Tokens used — input: {usage.input_tokens}, output: {usage.output_tokens}")

    return filename


if __name__ == "__main__":
    # Demo: run with a sample source text, or pass args on the command line
    if len(sys.argv) > 1:
        # Quick CLI: python music_project.py "your text here" "genre" "emotion"
        text = sys.argv[1]
        genre = sys.argv[2] if len(sys.argv) > 2 else None
        emotion = sys.argv[3] if len(sys.argv) > 3 else None
    else:
        text = (
            "I'm trapped in concrete systems, faith like rust on wire. "
            "Every door I open leads to another locked room. "
            "But there's something underneath — a heat that won't go out, "
            "a voice that says keep moving even when the map is ash."
        )
        genre = "dark boom-bap"
        emotion = "haunted resilience"

    output_file = music_project(
        source_text=text,
        genre_vibe=genre,
        emotional_target=emotion,
    )
    print(f"\nDone. Open {output_file} to review and copy into {'{'}Suno/Udio{'}'}.")
