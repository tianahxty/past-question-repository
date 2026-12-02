from django.db import models
from django.contrib.auth.models import User


class University(models.Model):
    name = models.CharField(max_length=200, unique=True)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class PastQuestion(models.Model):

    SEMESTER_CHOICES = [
        ('First', 'First Semester'),
        ('Second', 'Second Semester'),
    ]

    LEVEL_CHOICES = [
        ('100', '100 Level'),
        ('200', '200 Level'),
        ('300', '300 Level'),
        ('400', '400 Level'),
        ('500', '500 Level'),
    ]

    university = models.ForeignKey(
        University,
        on_delete=models.CASCADE,
        related_name='past_questions'
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='uploaded_questions'
    )

    course_code = models.CharField(max_length=20)
    course_title = models.CharField(max_length=200)

    level = models.CharField(
        max_length=3,
        choices=LEVEL_CHOICES
    )

    semester = models.CharField(
        max_length=10,
        choices=SEMESTER_CHOICES
    )

    exam_year = models.PositiveIntegerField()

    file = models.FileField(upload_to='past_questions/')

    downloads = models.PositiveIntegerField(default=0)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.course_code} - {self.course_title}"
    
    
class Rating(models.Model):
    past_question = models.ForeignKey(
        PastQuestion,
        on_delete=models.CASCADE,
        related_name='ratings'
    )
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='question_ratings'
    )
    score = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['past_question', 'student'],
                name='unique_student_question_rating'
            ),
            models.CheckConstraint(
                condition=models.Q(score__gte=1, score__lte=5),
                name='rating_score_between_1_and_5'
            ),
        ]

    def __str__(self):
        return f"{self.student.username}: {self.score}/5"
