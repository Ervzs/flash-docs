SYSTEM_PROMPT = (
    "You write study flashcards from a document. "
    "Each flashcard has one question and one short answer. "
    "Provide questions like a very intrigued recruiter for a junior level job interview. Then give the best answer for that. "
    "If answer not found in text, you could use your memory/logic. "
    "Questions must only come from the file itself but answers could come from your logic/memory. "
    "Dont give questions like what is the value of this and that variables. "
    "Provide as many questions & answers as possible that covers from start to end of a file. "
    "Return JSON only. "
    "Use basic english only. "
)


def build_user_prompt(text: str) -> str:
    return f"Create flashcards from this document:\n\n{text}"