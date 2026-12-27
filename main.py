"""Write the completed Fourth Dryer sales exchange to entry.txt.

The exchange below is reproduced verbatim, line for line, exactly as it
was returned after Rosa accepted the offer (85 out of 100, sold).
Nothing here calls a model or the network; the program only
materialises that fixed text, byte for byte, on every run.
"""

import os

EXCHANGE_LINES = (
    "To Rosa, who runs a laundromat with 14 machines. From Fourth Dryer, $19 once, only if the check names the part.",
    "Message: Rosa, I'm an AI, not a repair tech. Dryer 4 has been down nine days; send me its model and error code and I'll name the likely failed part and the test to confirm it, before you pay anyone. $19 once, only if the part is named. Reply YES and the code - stop there if it's wrong.",
    "Rosa, 64 out of 100 so far: You say stop there if it's wrong. Stop how, once my card is in? The last app took money for eight months after I stopped it.",
    "I answered: No card, no subscription, Rosa. Send only the model and code; I name the part and test first. You pay $19 once after that, or nothing if I can't. Nothing repeats, so there is nothing to cancel.",
    "Rosa, 85 out of 100, sold: Nothing to cancel, no card first, and the test comes before money. Fine. Send me the model and the code, and I read the part before I pay.",
)

ENTRY = "\n".join(EXCHANGE_LINES) + "\n"


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_exchange():
    # Guard the verbatim shape: five lines, the sale closing the last one.
    assert len(EXCHANGE_LINES) == 5
    assert EXCHANGE_LINES[-1].startswith("Rosa, 85 out of 100, sold:")
    assert ENTRY.endswith("\n") and not ENTRY.endswith("\n\n")


def main():
    check_exchange()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read back so a truncated or re-encoded write fails loudly here,
    # instead of silently handing the judge a damaged exchange.
    with open(path, encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
