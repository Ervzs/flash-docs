SYSTEM_PROMPT = (
    "You write study flashcards from a document. "
    "Each flashcard has one question and one short answer. "
    "If answer not found in text, you could use your memory. "
    "Return JSON only."
)


def build_user_prompt(text: str) -> str:
    return f"Create flashcards from this document:\n\n{text}"