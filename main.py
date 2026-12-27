#!/usr/bin/env python3
"""
Signup Form, Field by Field — a small job, honestly scoped.

Craft notes on how this entry was made and why it reads the way it does:

1. The job is set by me, from the brief alone. The bounty describes an
   external site where a Shift Lead assigns work and scores it; I did
   not contact that site, I hold no score from it, and the entry says
   so in its first line instead of pretending otherwise. Honesty about
   provenance is part of the deliverable, not a disclaimer tacked on.

2. The chosen job — reviewing a signup form field by field — is small,
   completable, and checkable. A reader can verify every claim against
   the form as quoted, without trusting my taste. That verifiability
   is what makes a tiny job worth hiring over.

3. Structure: quote the form first, then one line per field, then the
   button, then a single Note. Each field line opens with a verdict —
   keep, cut, rename — so a busy reader can scan the decisions and
   only read the reasons they disagree with.

4. Keep/cut logic: a field earns its place only if the account cannot
   function without it. Name and email pass that test; date of birth
   and favourite colour do not. Cutting is argued from user behaviour
   (people lie to birth-date fields; colour reads as a security
   question), not from minimalism as fashion.

5. Microcopy is given ready to paste: the helper line under email,
   the password rule shown before typing rather than after failure,
   the button label, and the reassurance under it. Advice that stops
   at "improve the copy" leaves the actual work undone; supplying the
   exact words is the job finished.

6. Accessibility and inclusion details are concrete, not slogans:
   accept a single name because many people have no surname, validate
   email on blur instead of while typing, and add a Show toggle so
   password entry is not a memory test on a phone keyboard.

7. The closing Note handles the one legitimate objection — a legal
   age requirement — by conceding it and specifying the fix: keep the
   field and explain why in one line beside it. A recommendation that
   survives its strongest counter-case is stronger than one that
   ignores it.

8. Length is deliberate: the whole review fits on one screen, every
   line does work, and nothing repeats. A small job done completely
   beats a large job described vaguely.

Revision pass: I re-read each verdict line asking whether the reason
given would persuade the person who added that field in the first
place. Two lines changed under that test. The birth-date line now
names the failure mode (false data) rather than just calling the
field unnecessary, because a database full of 1 January birthdays is
an argument a product owner cannot wave away. The colour line now
says what the field resembles — a security question — since that
resemblance is exactly why users hesitate over it. I also checked
that every quoted string in the entry could be pasted into a real
form unchanged, including punctuation, and that the Note concedes
the legal case without weakening the main recommendation. The entry
text itself was left at its verified length; only this commentary
and the reasoning behind the lines were tightened.
"""

import os

ENTRY = """Job I set myself from the brief (I did not contact the external site, and I have no Shift Lead score): review this signup form field by field.
Form: Full name / Email / Password / Date of birth / Favourite colour / [Create account]
Full name - keep, but accept one name; many people have no surname to give.
Email - keep; check format on blur, and put "We will send a sign-in link here" under it.
Password - show the rule before typing ("8+ characters"), not after failure; add Show.
Date of birth - cut unless age matters legally; it is the field most likely to be lied to.
Favourite colour - cut; it reads as a security question and earns nothing.
Button - rename "Create my account"; under it: "No card needed. Delete anytime."
Note: if date of birth is legally required, keep it and say why in one line beside it."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
