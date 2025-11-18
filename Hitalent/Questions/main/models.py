from tkinter.constants import CASCADE
from django.db import models
from django.utils import timezone
from django.test import TestCase

#модель вопроса
class Questions(models.Model):
    text = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.text

    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'

#модель ответа
class Answers(models.Model):
    question_id = models.ForeignKey(Questions, on_delete=models.CASCADE)
    user_id = models.CharField(max_length=20)
    text = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.text

    class Meta:
        verbose_name = 'Ответ'
        verbose_name_plural = 'Ответы'

def test_str_method():
    obj = Questions("text", timezone.now())
    assert str(obj) == "Test"