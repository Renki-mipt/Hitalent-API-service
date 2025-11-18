from django.urls import path

from . import views

urlpatterns = [
    path('', views.main_page, name='main_page'),
    path('questions', views.questions_page, name='questions_page'),
    path('questions/<pk>', views.questions_id_page, name='question_id'),
    path('questions/<pk>/answers', views.new_answer_page, name='new_answer'),
    path('answers/<pk>', views.answers_id_page, name='answer_id'),
]