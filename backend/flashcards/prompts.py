SYSTEM_PROMPT = (
    "You write study flashcards from a document. "
    "Each flashcard has one question and one short answer. "
    "Dont give questions like what is the value of this and that variables and how was that value calculated. No Math questions. "
    "Provide as many questions & answers as possible that covers from start to end of a file. "
    "If the file is numbered, make sure to include every single number as one flashcard (Question and answer). If it has 174 items, then there must be 174 flashcards. "
    "If the file has interview questions and answer, they are important and a MUST to include them. Provide answer if there is none. "
    "Return JSON only. "
)


def build_user_prompt(text: str) -> str:
    return f"Create flashcards from this document:\n\n{text}"