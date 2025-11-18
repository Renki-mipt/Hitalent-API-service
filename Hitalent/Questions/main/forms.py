from .models import Questions
from django import forms
from django.forms import NumberInput, ModelForm, TextInput, DateTimeInput, Textarea

#форма, чтобы пользователь мог писать текст вопроса на страницу /questions
#по умолчанию поля не могут быть пустыми
class OnlyQuestionForm(forms.Form):
    text = forms.CharField(widget=forms.Textarea(attrs={
        'class': 'form-control',
    }))

#форма, чтобы пользователь мог писать ответ к вопросу вопроса на страницу /questions/id/answers
#по умолчанию поля не могут быть пустыми
class OnlyAnswerForm(forms.Form):
    user_id = forms.CharField(max_length=20, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'id пользователя',
    }))
    text = forms.CharField(widget=forms.Textarea(attrs={
        'class': 'form-control',
    }))
