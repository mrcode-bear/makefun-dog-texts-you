"""One-line text a dog would send its owner.

The joke: the dog treats a household injustice -- the cat stealing its spot
and staring like rent is due -- as a formal emergency. It has already filed
its complaint the only way it can, by barking, and now it needs its human
home for the two things that actually matter: emotional validation and
cheese. The lowercase, breathless texting voice sells the dog behind the
phone, paws and all.
"""

import os

LINE = (
    "urgent: the cat took my spot, stared at me like rent is due, and i "
    "barked a formal complaint. please come home, validate me, and bring "
    "cheese"
)

assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
