from rest_framework import serializers

from .models import Document, FlashCard


class FlashCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlashCard
        fields = ["id", "question", "answer"]


class DocumentSerializer(serializers.ModelSerializer):
    flashcard_set = FlashCardSerializer(many=True, read_only=True)

    class Meta:
        model = Document
        fields = ["id", "title", "created_at", "flashcard_set"]