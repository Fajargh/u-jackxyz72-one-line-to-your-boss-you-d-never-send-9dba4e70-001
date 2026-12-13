"""One Line to Your Boss You'd Never Send.

Construction: instead of a generic "my boss is annoying" complaint, the
line names one exact, typed-and-deleted moment -- hearing your own idea
come back at all-hands in the boss's voice. The joke turns on a concrete
visual detail (the stolen chart explained upside down) and closes on the
credit theft itself: the boss thanking himself for the insight. That
keeps it specific, relatable, and honest to the no-consequences premise
in a single read, well inside the 200-character gate. The opening
"Loved hearing" is the deleted-message politeness cracking in real time:
it starts like the safe version everyone actually sends, then says the
part that would end the meeting.
"""

import os

LINE = (
    "Loved hearing my idea at all-hands in your voice — next time steal "
    "the slides too, because you explained my chart upside down and still "
    "thanked yourself for the insight."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only white space"
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
