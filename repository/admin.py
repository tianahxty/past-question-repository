from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import University, PastQuestion, Rating


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    search_fields = ('name', 'location')


@admin.register(PastQuestion)
class PastQuestionAdmin(admin.ModelAdmin):
    list_display = (
        'course_code',
        'course_title',
        'university',
        'level',
        'semester',
        'exam_year',
        'downloads',
    )

    list_filter = (
        'university',
        'level',
        'semester',
        'exam_year',
    )

    search_fields = (
        'course_code',
        'course_title',
    )
    
@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = (
        'past_question',
        'student',
        'score',
        'created_at',
    )

    list_filter = (
        'score',
        'created_at',
    )

    search_fields = (
        'past_question__course_code',
        'past_question__course_title',
        'student__username',
        'comment',
    )