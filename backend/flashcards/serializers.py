from rest_framework import serializers

from .models import Document, Flashcard


class FlashcardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Flashcard
        fields = ["id", "question", "answer"]


class DocumentSerializer(serializers.ModelSerializer):
    flashcard_set = FlashcardSerializer(many=True, read_only=True)

    class Meta:
        model = Document
        fields = ["id", "title", "created_at", "flashcard_set"]