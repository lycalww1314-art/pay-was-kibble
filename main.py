"""Print a house cat's one-line formal resignation letter."""

# Drafts considered:
# 1. "I quit: you feed me late, the litter box is beneath me, and the
#    dog got promoted." -- grievances, but no formal-letter voice.
# 2. "Dear management, I resign: nine years of night shifts and the
#    red dot still counts as unpaid overtime." -- the red dot is fun,
#    but it reads as a complaint, not a resignation memo.
# Revision: keep the memo format ("Effective immediately, I resign")
# and stack three terms-of-employment jokes a cat owner recognises:
# pay (kibble), hours (3 a.m.), and management closing doors the cat
# needed open. Twenty-one words, one sentence.
LINE = (
    "Effective immediately, I resign: the pay was kibble, the hours "
    "were 3 a.m., and management kept closing doors I needed open."
)


def main() -> None:
    print(LINE)
    try:
        from pathlib import Path

        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
