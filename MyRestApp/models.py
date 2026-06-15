from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=235, verbose_name="Заголовок")
    description = models.TextField(blank=True, verbose_name="Описание")
    complete = models.BooleanField(default=False, verbose_name="Выполнено")
    create_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата теста")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Задачи"
        verbose_name_plural = "Задачи"
        ordering = ["-create_at"]