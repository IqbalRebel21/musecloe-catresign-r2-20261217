#!/usr/bin/env python3
"""Cat's one-line resignation: candidate scoring and pairwise bracket.

Gate: exactly one line, at most 25 words, at most 200 characters.
Judging criteria (each scored out of 20):
  formal     -- reads as a formal resignation, on-subject
  laugh      -- sharp, surprising laugh, punch landing last
  relatability -- recognisable cat friction (feeding, litter,
                  6 a.m. yowling, ignored affection)
  originality -- avoids stock cat tropes (naps, cardboard boxes,
                  knocking things off surfaces)
  craft      -- formal register played straight, in a cat's voice
"""

# (text, formal, laugh, relatability, originality, craft)
CANDIDATES = [
    ("Dear Management, I resign: my litter box went unserviced, breakfast "
     "arrived late, and my affection was placed on administrative leave.",
     19, 20, 20, 18, 19),
    ("Dear Management, I resign: my 6 a.m. yowling was performance feedback, "
     "yet breakfast was late and my affection was returned unopened.",
     18, 19, 19, 18, 18),
    ("Dear Management, effective immediately I resign: breakfast was late, "
     "my litter box neglected, and my affection formally declined.",
     19, 16, 19, 15, 18),
    ("Dear Management, I resign because my 6 a.m. breakfast briefing was "
     "repeatedly ignored by senior staff.",
     18, 15, 17, 16, 17),
    ("Dear Management, I resign: I yowled at dawn, received no breakfast, "
     "and was petted only during your video calls.",
     16, 16, 18, 16, 15),
    ("Dear Management, I resign effective today: my litter box has missed "
     "every service deadline since Tuesday.",
     19, 15, 16, 15, 18),
    ("Dear Management, I resign: affection was requested at 6 a.m., denied, "
     "then demanded from me at midnight.",
     17, 17, 18, 16, 16),
    ("Dear Management, I resign because breakfast portions were reduced "
     "without consultation, explanation, or apology.",
     19, 14, 15, 14, 18),
    ("Dear Management, I resign: my dawn yowling met silence, my bowl met "
     "air, and my affection met a closed laptop.",
     16, 17, 18, 17, 17),
    ("Dear Management, effective immediately, I resign over late breakfast, "
     "an unclean litter box, and chronically unreturned affection.",
     19, 14, 19, 13, 17),
    ("Dear Management, I resign: you called my 6 a.m. yowling 'noise,' then "
     "slept through breakfast service.",
     16, 17, 18, 16, 15),
    ("Dear Management, I resign because my affection was accepted only when "
     "guests needed entertainment.",
     17, 15, 15, 16, 15),
    ("Dear Management, I resign: the litter box was overdue, breakfast was "
     "theoretical, and affection required an appointment.",
     18, 17, 18, 16, 17),
    ("Dear Management, I resign effective immediately: dawn yowling produced "
     "neither breakfast nor the respect my seniority deserves.",
     19, 15, 17, 15, 18),
    ("Dear Management, I resign: I requested breakfast politely at dawn and "
     "received a lecture on patience.",
     17, 15, 16, 15, 15),
    ("Dear Management, I resign because my litter box was treated as storage "
     "and my affection as optional.",
     17, 14, 16, 14, 15),
    ("Dear Management, I resign: breakfast arrived after my yowling, "
     "affection after my indifference, and respect never.",
     16, 17, 17, 16, 17),
    ("Dear Management, I resign effective today: my bowl was empty, my "
     "litter box full, and my affection unacknowledged.",
     18, 15, 19, 13, 16),
    ("Dear Management, I resign because 6 a.m. yowling was classified as "
     "misconduct rather than a breakfast request.",
     18, 17, 17, 17, 17),
    ("Dear Management, I resign: you ignored my affection, delayed my "
     "breakfast, and outsourced litter duty to 'later.'",
     16, 17, 18, 16, 15),
    ("Dear Management, I resign effective immediately: my affection was "
     "returned, my breakfast postponed, and my litter box forgotten.",
     19, 14, 18, 13, 17),
    ("Dear Management, I resign: seniority apparently means yowling at dawn "
     "while junior staff controls breakfast.",
     17, 16, 16, 16, 15),
    ("Dear Management, I resign because my request for affection was "
     "approved only after I withdrew it.",
     18, 16, 15, 17, 16),
    ("Dear Management, I resign: the breakfast schedule, litter rota, and "
     "affection policy all failed their annual review.",
     19, 15, 18, 15, 18),
]

BANNED_STOCK = ("nap", "cardboard", "knocking", "knocked")


def total(candidate):
    return sum(candidate[1:])


def validate(candidate):
    text = candidate[0]
    assert "\n" not in text, "entry must be one line"
    assert len(text.split()) <= 25, f"over 25 words: {text}"
    assert len(text) <= 200, f"over 200 characters: {text}"
    assert text.startswith("Dear Management,"), "must open formally"
    assert "resign" in text, "must actually resign"
    lowered = text.lower()
    for stock in BANNED_STOCK:
        assert stock not in lowered, f"stock trope used: {stock}"
    assert all(0 <= score <= 20 for score in candidate[1:])
    return text


def pairwise(a, b):
    """Higher total wins; laugh, then originality, break ties."""
    key_a = (total(a), a[2], a[4])
    key_b = (total(b), b[2], b[4])
    assert key_a != key_b, "pairwise tie must be resolved by scoring"
    return a if key_a > key_b else b


def run_bracket(candidates):
    """Single-elimination bracket in listed order, byes for odd counts."""
    pool = list(candidates)
    round_number = 1
    while len(pool) > 1:
        winners = []
        print(f"-- bracket round {round_number} ({len(pool)} alive) --")
        for i in range(0, len(pool) - 1, 2):
            winner = pairwise(pool[i], pool[i + 1])
            winners.append(winner)
            print(f"  {total(pool[i]):>3} vs {total(pool[i + 1]):>3}"
                  f" -> {total(winner)}: {winner[0]}")
        if len(pool) % 2:
            winners.append(pool[-1])
            print(f"  bye -> {total(pool[-1])}: {pool[-1][0]}")
        pool = winners
        round_number += 1
    return pool[0]


def main():
    assert len(CANDIDATES) >= 20, "need at least 20 candidates"
    for candidate in CANDIDATES:
        validate(candidate)

    ranked = sorted(CANDIDATES, key=total, reverse=True)
    print("== scores (formal/laugh/relatability/originality/craft) ==")
    for candidate in ranked:
        text = candidate[0]
        print(f"{total(candidate):>3}/100 {candidate[1:]} "
              f"[{len(text.split())}w/{len(text)}c] {text}")

    winner = run_bracket(CANDIDATES)
    assert winner is ranked[0], "bracket winner must top the scores"
    assert total(winner) - total(ranked[1]) >= 3, "win must be clear"

    entry = validate(winner)
    assert len(entry.split()) <= 20, "winner should stay at 20 words or fewer"

    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")

    print("== winner ==")
    print(entry)
    print(f"{len(entry.split())} words, {len(entry)} characters, "
          f"score {total(winner)}/100 "
          f"(runner-up {total(ranked[1])}/100)")
    print("wrote /output/entry.txt")


if __name__ == "__main__":
    main()
