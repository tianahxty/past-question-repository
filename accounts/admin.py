from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'university', 'department', 'level')
    list_filter = ('university', 'level')
    search_fields = ('user__username', 'department')