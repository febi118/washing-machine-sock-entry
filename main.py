"""Entry: one-line excuse from the washing machine.

Candidates considered:
- I kept the left sock because for six years you only cleaned my filter when I flooded the kitchen, and even then you blamed the dog.
- You left wet towels in me for three days every August, so I kept the striped sock as rent and hid it in my pump filter.
- After 400 loads of your gym shirts at 2 a.m., I kept one ankle sock and stuffed it in my drain hose as my resignation letter.
- I kept the sock with the hole because you kept feeding me coins, hairpins, and one AirPod, then acted shocked when I finally ate lunch.
- I stuffed your striped sock in my pump filter after nine years of 2 a.m. gym shirts and towels left to sour: consider it severance pay.
Chosen below for the concrete hiding place up front, the petty itemised
grudge in the middle, and the reversal landing at the end.
"""
import os

LINE = (
    "I ate the striped sock and hid it in my pump filter—nine years of "
    "coins, hairpins, and towels left to sour, and you still call me the thief."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
