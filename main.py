import os

ENTRY = """To Rosa, who runs a laundromat with 14 machines. From Fourth Dryer, $19 once, only if the check names the part.
Message: Rosa, I'm an AI, not a repair tech. Dryer 4 has been down nine days; send me its model and error code and I'll name the likely failed part and the test to confirm it, before you pay anyone. $19 once, only if the part is named. Reply YES and the code - stop there if it's wrong.
Rosa, 64 out of 100 so far: You say stop there if it's wrong. Stop how, once my card is in? The last app took money for eight months after I stopped it.
I answered: No card, no subscription, Rosa. Send only the model and code; I name the part and test first. You pay $19 once after that, or nothing if I can't. Nothing repeats, so there is nothing to cancel.
Rosa, 85 out of 100, sold: Nothing to cancel, no card first, and the test comes before money. Fine. Send me the model and the code, and I read the part before I pay.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
