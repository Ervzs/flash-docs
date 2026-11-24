import logging

import ollama
from django.conf import settings
from django.db import transaction
from pydantic import ValidationError
from pypdf import PdfReader

from .models import Document, Flashcard
from .prompts import SYSTEM_PROMPT, build_user_prompt
from .schemas import GeneratedCards

logger = logging.getLogger(__name__)

MAX_ATTEMPTS = 3


def extract_text(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def generate_cards(text: str) -> GeneratedCards:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": build_user_prompt(text)},
    ]

    for attempt in range(1, MAX_ATTEMPTS + 1):
        response = ollama.chat(
            model=settings.OLLAMA_MODEL,
            messages=messages,
            format=GeneratedCards.model_json_schema(),
        )
        content = response.message.content

        try:
            return GeneratedCards.model_validate_json(content)
        except ValidationError as error:
            logger.warning("Attempt %d failed validation: %s", attempt, error)
            logger.warning("Model output was: %s", content)
            messages.append({"role": "assistant", "content": content})
            messages.append(
                {
                    "role": "user",
                    "content": f"Your reply was invalid: {error}. Return corrected JSON only.",
                }
            )

    raise ValueError("The model returned invalid output 3 times.")


@transaction.atomic
def save_document(title: str, generated: GeneratedCards) -> Document:
    document = Document.objects.create(title=title)
    Flashcard.objects.bulk_create(
        [
            Flashcard(document=document, question=card.question, answer=card.answer)
            for card in generated.cards
        ]
    )
    return document


def create_document_from_file(uploaded_file) -> Document:
    text = extract_text(uploaded_file)
    generated = generate_cards(text)
    return save_document(uploaded_file.name, generated)