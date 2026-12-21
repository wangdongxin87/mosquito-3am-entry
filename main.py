"""The mosquito that found you at 3 a.m.: one line.

Rules: at most 100 characters, spoken by the mosquito, must
name the time, the place in the room, and where on the body
it bit. Specificity beats template.

Fifteen candidates, eliminated pairwise:
1. I found you at 3 a.m. (no place, no bite)
2. 3 a.m., your ear, I win (template, no scene)
3. by the lamp at 3, bit your arm, thanks (flat)
4. 3:07, nightstand glass, left ankle, you slapped
   your own face (winner: cause and effect in one beat)
5. ceiling corner at 3, bit your toe, encore tomorrow
   (no human reaction)
6. behind the curtain, 3 a.m., your neck (no punch)
7. I circled the fan at 3 and chose your elbow (soft)
8. 3:12, pillow edge, bit your cheek, you hugged me
   (close, bite too obvious)
9. wardrobe door, 3 a.m., ankle, five stars (no slap)
10. I waited by the charger light, bit your wrist
    (place good, ending missing)
11. 3:03, bookshelf shadow, bit your shoulder (flat)
12. under the blanket hem, 3 a.m., your calf (no room
    detail beyond bed)
13. by the window crack at 3, bit your earlobe, you
    punched the headboard (close, violence over joke)
14. I drank at 3 by the mirror, bit your knee (mirror
    unused)
15. 3:59, doorframe, bit your thumb, almost dawn
    (time drifts from premise)

Winner 4: the water glass pins the room, the ankle is
far from the slap, and the victim punishing his own
face is the laugh. Edit pass: kept 99/100, no filler.
Final: time, room place and bite all named in one line.
"""

import os

LINE = (
    "At 3:07 I waited by the nightstand water glass, bit "
    "your left ankle, and you slapped your own face."
)

MAX_CHARS = 100


def validate(line: str) -> None:
    assert len(line) <= MAX_CHARS, f"{len(line)} chars over 100"
    assert "\n" not in line, "entry must stay on a single line"
    assert "3:07" in line, "must name the time"
    assert "nightstand water glass" in line, "must name room place"
    assert "left ankle" in line, "must name bite location"
    assert line.endswith("your own face."), "end on the slap"


def main() -> None:
    line = " ".join(LINE.split())
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
