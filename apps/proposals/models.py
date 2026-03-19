from django.db import models
from django.conf import settings
from apps.projects.models import Project


class Proposal(models.Model):
    class StatusChoices(models.TextChoices):
        PENDING = "pending", "Ожидает"
        ACCEPTED = "accepted", "Принят"
        REJECTED = "rejected", "Отклонен"

    project = models.ForeignKey(
        Project, 
        on_delete=models.CASCADE, 
        related_name="proposals",
        verbose_name="Проект"
    )
    freelancer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="proposals",
        verbose_name="Фрилансер"
    )
    message = models.TextField(verbose_name="Сопроводительное письмо")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Предлагаемая цена")
    status = models.CharField(
        max_length=20, 
        choices=StatusChoices.choices, 
        default=StatusChoices.PENDING,
        verbose_name="Статус"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата отклика")

    class Meta:
        verbose_name = "Отклик"
        verbose_name_plural = "Отклики"
        ordering = ["-created_at"]
        unique_together = ["project", "freelancer"] # Один фрилансер - один отклик на проект

    def __str__(self):
        return f"Отклик от {self.freelancer.username} на {self.project.title}"
