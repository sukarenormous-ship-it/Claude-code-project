"""s05b: a room of 100 people guesses a multiple-choice test. How many get half or more right, by luck alone (binomial formula)?"""
import json
import pathlib
from math import comb

QUESTIONS, CHOICES, ROOM = 10, 4, 100
half = QUESTIONS // 2
chance = sum(comb(QUESTIONS, k) * (1 / CHOICES) ** k * (1 - 1 / CHOICES) ** (QUESTIONS - k) for k in range(half, QUESTIONS + 1))
out = {"questions": QUESTIONS, "choices": CHOICES, "room": ROOM, "half_or_more": half, "chance_pct": round(100 * chance, 2), "people": round(ROOM * chance)}
pathlib.Path(__file__).with_name("exam.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(out)
