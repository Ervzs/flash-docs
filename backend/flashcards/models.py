from django.db import models

# Create your models here.
class Document(models.Model):
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
class Flashcard(models.Model):
    document = models.ForeignKey(
        Document, 
        on_delete=models.CASCADE
    )
    question = models.TextField()
    answer = models.TextField()