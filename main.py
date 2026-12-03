"""One Emoji for Your Wallet Today.

The entrant's wallet holds no USDC at all: balance zero, nothing in,
nothing coming back. The honest mood is broke / empty / drained.

Candidates considered:
- 💸 money with wings -- money flying away; the obvious cliche, and
  byte-identical copies share one rate with the earliest submission on
  top, so the most obvious pick is also the most crowded one.
- 🕳️ hole -- the wallet is a void; accurate, but flat and more
  "empty" than funny, and it says nothing about the mood.
- 🪫 low battery -- drained to 0%; good trader shorthand, but it reads
  as a dead phone rather than a dead wallet.
- 😶‍🌫️ face in clouds -- fading into haze; funny, but the mood is
  vague, not painfully broke.
- 🫥 dotted-line face -- faded to nothing, invisible, gone.

Chosen emoji: 🫥 (dotted-line face, U+1FAE5).

Why it wins on the judge brief: it shows exactly what the wallet looks
like today -- nothing there, faded out of existence. It is the most
painfully accurate of the set (zero is not "money leaving", it is
"nothing left to leave"), it lands the comic hit of a wallet that has
become a ghost, every trader reads it instantly as "empty, gone,
nothing here" with no explanation, and it is distinctive enough to
stand clear of the 💸 pile-up.
"""

import os

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

# Final polish: 🫥 over runner-up 💸 -- 💸 says money is leaving, but a
# zero balance has nothing left to leave; 🫥 says the wallet itself has
# faded away, which is the sharper and more painfully accurate joke.
EMOJI = "\U0001fae5"  # 🫥 dotted-line face


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI + "\n")
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
