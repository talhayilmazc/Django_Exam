from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

from .models import Question, Choice, Submission


@login_required
def course_details(request: HttpRequest) -> HttpResponse:
    """
    Shows the course details + mock exam.

    GET:
        - Show questions and choices.
    POST:
        - Evaluate submitted answers.
        - Save a Submission.
        - Show score.
    """
    questions = Question.objects.all().order_by("id")
    context = {"questions": questions}

    if request.method == "POST":
        selected_choices = []
        score = 0
        total = 0

        for question in questions:
            total += question.grade
            choice_id = request.POST.get(f"question_{question.id}")
            if choice_id:
                choice = Choice.objects.get(id=int(choice_id))
                selected_choices.append(choice)
                if choice.is_correct:
                    score += question.grade

        submission = Submission.objects.create(user=request.user)
        submission.selected_choices.set(selected_choices)

        context.update(
            {
                "score": score,
                "total": total,
                "submission": submission,
                "submitted": True,
            }
        )

    return render(request, "course_details_bootstrap.html", context)
