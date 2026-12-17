"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Three candidates weighed against the lessons file:
1. the app forgot my WiFi password (the prompt's own example;
   guaranteed crowded cluster),
2. "works on my machine" as a ticket (real symbol, but worn
   smooth by a thousand entries and not self-incriminating),
3. a cleanup script run on prod, 3,412 test users deleted,
   because the red banner "looked decorative": the reporter
   convicts himself in the subject line, with an exact count.
Picked 3: one breath, precise evidence, fault unmistakable,
ends on the reporter's own quoted excuse. Gate: 200 chars.
"""

import os

LINE = (
    "Bug: cleanup deleted all 3,412 test users; I ran it on prod "
    "because the red banner 'looked decorative.'"
)


def sanity(line):
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate is 200")
    if "3,412" not in line or "I ran it" not in line:
        raise ValueError("evidence or confession went missing")
    return line


def emit(line):
    target_dir = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


if __name__ == "__main__":
    text = sanity(LINE)
    saved = emit(text)
    print(text)
    print(f"[{len(text)}/200 chars -> {saved}]")
