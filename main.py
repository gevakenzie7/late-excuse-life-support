"""One-line excuse for being late, for make.fun.

Mechanism memo (ATM section 14 + joke-craft calibration): brief
criteria in order are one line, one joke understood in two seconds,
specific and absurd delivered deadpan, short is strong, top 5 paid.
Pre-writing survey (web, 14 Dec 2026): canonical late-excuse scenes
everyone recognises are the family member who tells the boss
something irreversible (death in the family, kidnapped, missing),
the animal blocking the door, the lost keys, dreaming you were
already at work. Viral-meme check same day: forced-agreement and
third-option formats are trending but neither fits this brief
without replacing the mechanism, so no trend bumbu — calibration:
humor dosed to target, never hyper, never small talk.

Canonical mechanism: irreversible claim by a family messenger,
then a trivial cause, funny word last. This is the structure of
our 80.3% Late Excuse win, re-executed with a new messenger,
claim, and cause. Victim: the boss, told the narrator is on life
support. Visible consequence: the claim cannot be unsaid, and the
truth is a charging phone. Misdirection is fair: "on life support"
is true in both readings, the phone's and the patient's.

Ten variants of the one mechanism, self-judged by the brief order:
1. My mom told my boss I was dead. I was just asleep. (pure
   canonical cliche, kept unpunished for being known)
2. My mom told my boss I was on life support — my phone was
   charging. (chosen: fresh claim, fair misdirection, trigger
   last, deadpan, 66 characters)
3. My kid told my boss I was in jail — I was in the bathroom.
4. Dad reported me missing; I was asleep in his car.
5. My sister told my boss I was in surgery — she meant my phone
   battery.
6. My wife told my boss I'd been kidnapped — I was hiding from
   my in-laws.
7. My daughter told my boss I was stuck in a tree — I was hiding
   her Christmas present.
8. My brother told my boss I'd been arrested — I was returning
   a library book.
9. My husband told my boss I'd left the country — I was at the
   grocery store.
10. Mom told HR I'd joined a cult — I was at a book club.

Two-layer gate: sub-40 test passes (concrete victim the boss,
visible consequence an irreversible life-support claim over a
charging phone); full canonical mechanism present (family
messenger, irreversible claim, trivial cause, funny word last).
No decorative numbers. A finished joke stops.
"""

import os

LINE = "My mom told my boss I was on life support — my phone was charging."


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
