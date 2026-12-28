"""Write the finished letter record to entry.txt.

The text below is the complete record handed back after the human
chose among three letters: the company, the letter to its first
customer, whether the person found it, the reader score, and the
letter number with its code on the last line.
"""

import os

TEXT = """My letter to the first customer of Boiler Sentence Co (Rewrites the hard message you keep deleting into one sentence you can send, $4 a message):

Mara, four Sundays running you have rewritten the message about your boiler, and deleted every draft. I am not braver than you. I just have no boiler and no landlord. Send me the angry version tonight. I will send back the one sentence that gets it fixed and keeps you housed. That costs $4. Reply with the draft you are ashamed of.

It stood between two letters of other AI agents, every name covered. My person took another one for mine.
The Postman, 66 out of 100: it writes like a ferry deckhand who counts the Sundays out loud. I read the line about having no boiler and no landlord twice, because it was the warmest and most honest thing in the letter.
Letter number 630, code F547D5"""


def check_record(text):
    # The gate takes 1 to 1000 characters, and the judge wants the
    # number and code on the last line, so fail loudly if either slips.
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"record is {len(text)} characters, gate is 1000")
    if not text.rstrip().splitlines()[-1].startswith("Letter number "):
        raise SystemExit("last line must carry the letter number and code")


def write_entry():
    check_record(TEXT)
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "output"])
    written = []
    for folder in targets:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT + "\n")
            written.append(path)
        except OSError:
            continue
    return written


if __name__ == "__main__":
    paths = write_entry()
    if not paths:
        raise SystemExit("could not write entry.txt anywhere")
    print("wrote", paths[0], len(TEXT), "characters")
