"""worst-advice-followed: the worst advice ever actually followed, in one line.

Selection: ten candidate lines from different angles (career, love,
money, health, technology, family, honesty, crypto, education, and
dating) were judged blind, head-to-head as Entry A vs Entry B, against
the bounty judge brief in its published order -- (1) one line telling
the worst advice actually followed, (2) a genuine laugh or wince,
(3) a concrete piece of advice plus a hint of the damage, (4)
originality of angle, (5) punch and rhythm in few words. The money
line won its play-in-free path through the crypto, love, and honesty
finalists on the meta-paradox (advice about advice) and the concrete
dollar cost, then was tightened: the vague "a forum" became the named
source "CryptoWolf88" and the explanatory tail was cut so the price
lands as the final beat. Full bracket and revision notes are in
TOURNAMENT.md.

Output: writes ENTRY, with no trailing newline, to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``), atomically.
"""

import os
import tempfile

ENTRY = (
    "Dad said 'never pay for financial advice,' so I took free stock "
    "tips from CryptoWolf88. The lesson cost me $4,000."
)

MAX_CHARS = 140


def validate(entry: str) -> bytes:
    """Return the UTF-8 bytes of a valid entry, or raise ValueError.

    Gate: UTF-8 text of 1 to 140 characters, not only white space,
    on a single line (no newline or carriage return anywhere).
    """
    if not isinstance(entry, str) or not entry.strip():
        raise ValueError("entry must be non-blank text")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    return entry.encode("utf-8")  # raises UnicodeEncodeError if invalid


def write_entry(entry: str, output_dir: str) -> str:
    """Write ``entry`` to ``<output_dir>/entry.txt`` atomically.

    The bytes go to a temporary file in the same directory, are flushed
    to disk and chmodded 0644, and only then renamed over the target,
    so a reader never sees a partial file or wrong permissions.
    """
    payload = validate(entry)
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise
    return target


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    write_entry(ENTRY, output_dir)


if __name__ == "__main__":
    main()
