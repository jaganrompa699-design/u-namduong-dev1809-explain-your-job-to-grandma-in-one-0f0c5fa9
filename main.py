"""Write the explain-your-job-to-grandma line to /output/entry.txt.

Revision: the prompt-engineer draft needed Grandma to already know what a
robot making things up means. The final line names the job, says plainly
what the work is, and lands on a kitchen-table image she owns: a bouncer
at a church picnic. One sentence, 23 words, inside the 200-character gate.
"""

import os

ENTRY = (
    "I'm a content moderator, Grandma: I read strangers' rudest comments "
    "all day and toss them out, like a bouncer at a church picnic.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
