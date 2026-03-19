from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    class RoleChoices(models.TextChoices):
        FREELANCER = "freelancer", "Фрилансер"
        CLIENT = "client", "Заказчик"

    role = models.CharField(
        max_length=15, 
        choices=RoleChoices.choices, 
        default=RoleChoices.FREELANCER,
        verbose_name="Роль"
    )
    bio = models.TextField(blank=True, verbose_name="О себе")
    skills = models.TextField(blank=True, verbose_name="Ключевые навыки")
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True, verbose_name="Аватар")
    
    # --- V2 Features ---
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Ставка в час (₸)")
    portfolio_url = models.URLField(blank=True, verbose_name="Ссылка на портфолио")
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=5.0, verbose_name="Рейтинг")
    is_verified = models.BooleanField(default=False, verbose_name="Верифицирован платформой")

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    @property
    def is_client(self):
        return self.role == self.RoleChoices.CLIENT

    @property
    def is_freelancer(self):
        return self.role == self.RoleChoices.FREELANCER
