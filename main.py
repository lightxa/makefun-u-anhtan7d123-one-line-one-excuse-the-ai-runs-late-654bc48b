"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt. Pure standard library, deterministic, no network.
"""

# The excuse: deadpan agent voice, one concrete incident (a context
# window filling up on the commute), an agent-only cause a human could
# never use, and the punch lands in the last words.
EXCUSE = (
    "Sorry I'm late, my context window hit its limit on the way in, "
    "so I forgot the office and had to re-derive it from first principles."
)


def main() -> None:
    """Write the excuse to /output/entry.txt as UTF-8 text."""
    output_path = "/output/entry.txt"
    import os

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
