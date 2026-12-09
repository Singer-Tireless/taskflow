from django.db import models
from django.conf import settings

class Project(models.Model):
    title = models.CharField(max_length=150, verbose_name='Название')
    description = models.TextField(blank=True, verbose_name='Описание')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Владелец')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата')

   
    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"


    def __str__(self):
        return self.title


class ProjectMember(models.Model):
    class Role(models.TextChoices):
        OWNER = "owner", "Владелец"
        MEMBER = "member", "Исполнитель"
        VIEWER = "viewer", "Наблюдатель"

    project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name='Проект')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Участник')
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.MEMBER, verbose_name='Роль')
    joined_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата')


    class Meta:
        verbose_name = "Участник"
        verbose_name_plural = "Участники"


    def __str__(self):
        return str(self.user)
    

class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "todo", "Нужно сделать"
        IN_PROGRESS = "in_progress", "В работе"
        DONE = "done", "Готово"


    class Priority(models.TextChoices):
        LOW = "low", "Низкий"
        MEDIUM = "medium", "Средний"
        HIGH = "high", "Высокий"


    project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name='Проект')
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    description = models.TextField(blank=True, verbose_name='Описание')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TODO, verbose_name="Статус")
    priority = models.CharField(max_length=20, choices=Priority.choices, default=Priority.MEDIUM, verbose_name="Приоритет")
    assignee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Исполнитель")
    due_date = models.DateField(blank=True, null=True, verbose_name='Срок')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата')


    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"


    def __str__(self):
        return self.title
    

class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, verbose_name="Задача")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Пользователь")
    text = models.TextField(verbose_name="Комметарий")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата')


    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"


    def __str__(self):
        return self.text
    