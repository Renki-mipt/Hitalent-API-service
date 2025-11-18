from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Questions, Answers
from .forms import OnlyQuestionForm, OnlyAnswerForm
from datetime import datetime
from django.views.generic import DetailView

#Стартовая страница, не нужна особо, но при расширении сервиса пригодится
def main_page(request):
    data = {'title': 'Приветствую на сайте вопросови ответов!',
            'values': [3, 2, 1],
            'final': 'Поехали!'}
    return render(request, 'main/index.html', data)

#обработка страницы с вопросами
def questions_page(request):
    error = ''
    if request.method == 'POST':    #обработка кнопки добавления вопроса
        form = OnlyQuestionForm(request.POST)
        if form.is_valid():
            Questions.objects.create(text=form.cleaned_data['text'], created_at=datetime.now())
            return redirect('questions_page')
        else:
            error = 'Некорректные данные'
    form = OnlyQuestionForm    #добавляем форму для новых вопросов
    questions = Questions.objects.all()
    data = {'form': form, 'error': error, 'questions': questions}
    return render(request, 'main/questions.html', data)

#обработка динамической страницы вопроса
def questions_id_page(request, pk):
    error = ''
    if (pk.isdigit()):    #Проверяем корректность адреса, должен заканчиваться на число
        q_id = int(pk)
        if request.method == 'POST':    #обработка кнопки удаления вопроса
            Questions.objects.filter(id=q_id).delete()
            return redirect('questions_page')
        question = Questions.objects.get(id = q_id)    #достаём вопрос из базы
        answers = Answers.objects.filter(question_id = q_id)    #достаём ответы на него из быза
        data = {'question': question, 'answers': answers,'error': error}
        return render(request, 'main/question_id.html', data)

#добавление ответа к вопросу
def new_answer_page(request, pk):
    error = ''
    if (pk.isdigit()):  # Проверяем корректность адреса, должен заканчиваться на число
        q_id = int(pk)
        if request.method == 'POST':  # обработка кнопки добавления вопроса
            form = OnlyAnswerForm(request.POST)
            if form.is_valid():
                Answers.objects.create(question_id=Questions.objects.get(id = q_id), user_id=form.cleaned_data['user_id'],
                                   text=form.cleaned_data['text'], created_at=datetime.now())
                return redirect('questions_page')
            else:
                error = 'Некорректные данные'
        form = OnlyAnswerForm
        data = {'error': error, 'form': form}
        return render(request, 'main/new_answer.html', data)

#обработка динамической страницы ответа
def answers_id_page(request, pk):
    error = ''
    if (pk.isdigit()):    #Проверяем корректность адреса, должен заканчиваться на число
        q_id = int(pk)
        if request.method == 'POST':    #обработка кнопки удаления вопроса
            Answers.objects.filter(id=q_id).delete()
            return redirect('questions_page')
        answer = Answers.objects.get(id = q_id)    #достаём ответ из базы
        data = {'answer': answer,'error': error}
        return render(request, 'main/answer_id.html', data)