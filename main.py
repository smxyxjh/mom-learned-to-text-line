"""Mom's first text: all caps, no punctuation, total confidence.

The entry asks for the text message a mother sends the first time
she gets a phone. This module stores the chosen message as a
constant, validates the traits that make it read as genuinely
mom-typed (shouting capitals, no sentence punctuation, one line),
and prints it unchanged.

Here the validator protects the comedy from well-meaning cleanup:
lowercasing a word, adding a question mark, or inserting a comma
would all make the message more correct and far less true.
"""

# The entry sentence, kept verbatim, capitals and all. Do not
# "fix" its punctuation; the missing punctuation is the point.
ENTRY_SENTENCE = (
    "HI HONEY ITS MOM WHY IS IT SHOUTING AND WHO IS AUTOCORRECT "
    "HE CHANGED SOUP TO SOAP CALL ME ON THE REAL PHONE"
)

# Shape limits for a single burst of mom texting. Long enough to
# fit a greeting, a confusion, and a demand; short enough that it
# still feels like one breathless send rather than a letter.
MIN_CHARACTERS = 60
MAX_CHARACTERS = 220
MIN_WORDS = 12
MAX_WORDS = 36

# Characters a first-time texter in full caps lock would not use.
# Their absence is deliberate, so the validator enforces it.
FORBIDDEN_PUNCTUATION = ".,!?;:'\""


def validate_sentence(sentence: str) -> str:
    """Return ``sentence`` unchanged, or raise ``ValueError``.

    Checks, in order: non-empty text, exactly one line, no leading
    or trailing whitespace, no double spaces, every cased letter in
    uppercase, no forbidden punctuation, and character and word
    counts inside the agreed range for one text message.
    """
    if not sentence:
        raise ValueError("entry sentence is empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("entry sentence has surrounding whitespace")
    if "  " in sentence:
        raise ValueError("entry sentence contains a double space")
    if sentence != sentence.upper() or not sentence.startswith("HI HONEY "):
        raise ValueError("message must shout its greeting in full uppercase")
    found = [mark for mark in FORBIDDEN_PUNCTUATION if mark in sentence]
    if found:
        raise ValueError(f"forbidden punctuation present: {''.join(found)}")
    if not MIN_CHARACTERS <= len(sentence) <= MAX_CHARACTERS:
        raise ValueError(f"character count out of range: {len(sentence)}")
    words = sentence.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count out of range: {len(words)}")
    return sentence


def main() -> None:
    """Validate the entry sentence, then print it exactly once."""
    print(validate_sentence(ENTRY_SENTENCE))


if __name__ == "__main__":
    main()
