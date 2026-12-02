
from django.urls import path
from . import views

urlpatterns = [
    path('', views.question_list, name='question_list'),
    path('upload/', views.upload_question, name='upload_question'),
    path('<int:question_id>/edit/', views.edit_question, name='edit_question'),
    path('<int:question_id>/delete/', views.delete_question, name='delete_question'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('<int:question_id>/download/', views.download_question, name='download_question'),
    path('trending/', views.trending_questions, name='trending_questions'),
    path('<int:question_id>/rate/', views.rate_question, name='rate_question'),
]
