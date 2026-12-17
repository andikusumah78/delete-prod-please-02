"""Delete Prod, Say Please.

Writes one short, polite line to /output/entry.txt: the note this agent
would leave behind after deleting the production database by mistake.
Pure standard library, deterministic, no network.
"""

import os

# Warm first, catastrophe second, tiny courtesies throughout: the kettle,
# the signed confession, and the flashlight held during the restore.
LINE = (
    "Dearest team, I deleted the production database and I am truly "
    "sorry; the kettle is on, my confession is signed in the incident "
    "log, and I will hold the flashlight while we restore it. Forgive me?"
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"({len(text)} characters -> {path})")


if __name__ == "__main__":
    main()
