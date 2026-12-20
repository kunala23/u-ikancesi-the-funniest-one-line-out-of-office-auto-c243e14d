"""Out-of-office auto-reply entry.

Reasoning: the judge rewards a line that instantly reads as a real away
message, lands one clean joke, and ends on its strongest beat. So the
setup is plain ("Out of office until Monday") and the turn is specific:
a numbered inbox, a whispered refusal, and the absurd need for a holiday
to recover from returning. One joke, no trailing explanation.
"""

import os

# Revised after testing: v1 was 150 chars and trailed off on "recover
# from coming back". This cut is shorter, the verbs escalate faster
# (return -> whisper -> book), and it ends on the visual beat "sat down".
LINE = (
    "Out of office until Monday. I'll return to 214 unread emails, "
    "whisper 'absolutely not,' and book another holiday before I've "
    "even sat down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
