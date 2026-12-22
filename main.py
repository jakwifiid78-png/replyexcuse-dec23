"""Funniest One-Line Excuse for Forgetting to Reply.

Reasoning behind the line: the most relatable late-reply failure is not
ignoring someone, it is answering them completely inside your own head and
then genuinely believing the conversation is handled. That mental reply is
usually thorough, polite, and final, which is exactly why nothing ever gets
typed. The joke needs a culprit, so the phone gets blamed for feeling left
out of a conversation that happened without it. Giving the device a small,
petty emotion makes the excuse feel specific instead of generic, and the
apology at the front keeps it charming rather than defensive. One sentence,
well under the 200-character limit, and it lands without any setup.
"""

import os

# Structure: apology first, then the mental-reply confession, then the
# punchline that the excluded phone refused to deliver a reply it never saw.
# Kept short on purpose: a one-liner excuse should not need a second breath.
LINE = (
    "Sorry, I replied so thoroughly in my head that my phone, feeling "
    "excluded, refused to pass it on."
)


def main():
    # The harness reads exactly one text file, so create the output
    # directory if needed and write the single line as UTF-8, no extras.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
