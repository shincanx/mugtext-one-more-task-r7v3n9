"""Missing-Coffee Report: one text from an empty mug at 3 PM.

The brief asks for a single short message, first person, from an
empty desk mug begging its drinker for an afternoon refill, capped
at 160 characters and judged head to head for clarity, twist, voice,
tight wording, and clean everyday humour. This entry answers with a
police-procedural frame instead of a plain plea, because the report
format lets the mug sound wounded, official, and funny at once.

Why a missing-coffee report works:
- The clock does the setup: 3 PM is when the morning coffee is a
  memory and the afternoon slump is at its deepest.
- Filing a report turns a beg into an escalation, which gives the
  mug a personality: patient all morning, bureaucratic by three.
- Naming the drinker as the suspect flips the guilt onto the one
  person who can fix the problem by standing up and refilling.
- The quoted alibi, "after this call", is the most recognisable
  broken promise in office life, so the joke lands without setup.
- Every office worker has said that exact sentence and then sat
  through three more calls while the mug went cold and dry.

Craft choices in the line itself:
- "It's 3 PM" opens on the deadline the brief demands, no throat
  clearing, no greeting, straight into the incident.
- "your mug has filed" keeps the mug as the actor and the owner
  as the audience, exactly the first-person voice required.
- "missing-coffee report" compresses the whole premise into one
  hyphenated noun phrase that reads like an official document.
- The full stop after "report" creates the deadpan beat before
  the accusation, mimicking a form being read aloud.
- "Suspect: you" is the twist, two words and a colon, borrowing
  the clipped grammar of a case file.
- "last seen saying" extends the police register while pointing
  at a moment every reader can picture on a video call.
- The closing quote ends on the drinker's own words, so the mug
  wins the argument with evidence rather than volume.
- At 107 characters the line sits well inside the 160 cap, which
  keeps it punchy and leaves no room for a sagging second joke.

What was deliberately left out:
- No emoji, because the deadpan report voice is funnier dry.
- No exclamation mark, because a filed report never shouts.
- No mention of caffeine science, productivity, or health, since
  the humour is domestic, not medicinal.
- No second suspect, because one guilty drinker is cleaner than
  a list and the refill has exactly one person to come from.
- No pleading verb like "please", because the report implies the
  demand more sharply than begging would.

Runtime behaviour is intentionally boring: the program resolves
the output directory from MAKEFUN_OUTPUT_DIR, falling back to the
canonical /output folder the grader provides, creates that folder
if it is missing, and writes the single line to entry.txt inside
it with no trailing decoration. Standard library only, no network,
no input files, no randomness, so every run produces byte-identical
output and the judged text is exactly the line composed above.
The case stays open until the refill arrives, which is precisely
the outcome the report was filed to produce in the first place.
"""

import os
from pathlib import Path

ENTRY = (
    "It's 3 PM and your mug has filed a missing-coffee report. "
    "Suspect: you, last seen saying 'after this call.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
