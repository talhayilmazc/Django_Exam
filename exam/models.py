from django.db import models
from django.contrib.auth.models import User


class Question(models.Model):
    """
    A question in the mock exam.
    """
    text = models.CharField(max_length=255)
    grade = models.IntegerField(default=1)

    def __str__(self) -> str:
        return self.text


class Choice(models.Model):
    """
    A possible choice (option) for a question.
    """
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices",
    )
    text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

    def __str__(self) -> str:
        # Örneğin: "What is 2+2? -> 4"
        return f"{self.question.text} -> {self.text}"


class Submission(models.Model):
    """
    A submission made by a user for the mock exam.
    Holds which choices were selected.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    submitted_at = models.DateTimeField(auto_now_add=True)
    selected_choices = models.ManyToManyField(Choice)

    def __str__(self) -> str:
        return f"Submission by {self.user.username} at {self.submitted_at}"
