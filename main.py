#!/usr/bin/env python3
"""One Line, One Whole Story (make.fun entry).

The program writes exactly one line to /output/entry.txt: a complete
tiny story with a character, a turn, and an ending that lands.

How the line was chosen
-----------------------
Drafts considered and set aside:
  * A lighthouse keeper whose last log entry shakes -- atmospheric, but
    the turn is only implied; mood more than story.
  * A parrot repeating "come home" in a dead husband's voice -- strong
    image, but the ending is a tableau, nothing changes on the page.
  * A woman selling her wedding ring for her daughter's violin --
    complete arc, but the recital payoff is the expected one.
  * The unplayed voicemail -- chosen. It has a real decision at its
    centre (saving the voice), a turn that recontextualises the saving
    (the message was never a farewell, it was an instruction), and an
    ending that is an action, not a feeling: "so she did." The dead
    father ends up doing what fathers do -- redirecting his daughter
    toward her mother -- and the three years of waiting become the
    story's engine rather than its decoration.

Every clause earns its place: "last" carries the death without stating
it, "only" shrinks the message to its one necessary sentence, and the
final three words close the loop the first clause opened.
"""

import os

ENTRY = (
    "For three years she kept her father's last voicemail unplayed, "
    "saving his voice for the day she needed it most; when that day "
    "came, he said only, 'Call your mother \u2014 she worries,' so she did."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): the story holds a person, a
# withheld object, and a turn inside one line. Considered ending on the
# voicemail itself; kept "so she did" because the action, not the message,
# is the resolution the brief asks a whole story to contain.
