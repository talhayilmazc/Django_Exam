from django.contrib import admin

from .models import Question, Choice, Submission


class ChoiceInline(admin.TabularInline):
    """
    Allows editing choices on the same page as the question.
    """
    model = Choice
    extra = 4


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    """
    Admin configuration for Question model.
    """
    inlines = [ChoiceInline]
    list_display = ("text", "grade")


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    """
    Admin configuration for Submission model.
    """
    list_display = ("user", "submitted_at")
    filter_horizontal = ("selected_choices",)
