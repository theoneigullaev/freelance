from django.db import models
from django.conf import settings


class Project(models.Model):
    class StatusChoices(models.TextChoices):
        OPEN = "open", "Поиск исполнителя"
        IN_PROGRESS = "in_progress", "В работе (Escrow Заблокирован)"
        UNDER_REVIEW = "under_review", "На проверке"
        COMPLETED = "completed", "Завершен (Оплачено)"

    title = models.CharField(max_length=255, verbose_name="Название проекта")
    category = models.CharField(max_length=100, blank=True, verbose_name="Категория")
    description = models.TextField(verbose_name="Описание задачи")
    budget = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Бюджет")
    deadline = models.DateField(blank=True, null=True, verbose_name="Дедлайн")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="projects",
        verbose_name="Заказчик"
    )
    status = models.CharField(
        max_length=20, 
        choices=StatusChoices.choices, 
        default=StatusChoices.OPEN,
        verbose_name="Статус"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создан")

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"
