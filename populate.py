import os
import django

# Указываем настройки Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
django.setup()

from apps.users.models import CustomUser
from apps.projects.models import Project
from apps.proposals.models import Proposal

def run():
    print("Создаем пользователей (Заказчики и Фрилансеры)...")
    
    # 3 Заказчика
    client1, _ = CustomUser.objects.get_or_create(username="TechCorp_KZ", email="client1@mail.com", defaults={"role": "client", "rating": 4.9, "is_verified": True, "bio": "Крупная IT компания"})
    client2, _ = CustomUser.objects.get_or_create(username="NeoStartup", email="client2@mail.com", defaults={"role": "client", "rating": 4.7, "is_verified": True, "bio": "Развиваем FinTech продукт"})
    client3, _ = CustomUser.objects.get_or_create(username="Ivan_Design_Studio", email="client3@mail.com", defaults={"role": "client", "rating": 5.0, "bio": "Бутиковая веб-студия"})
    
    # 2 Фрилансера (Исполнители)
    free1, _ = CustomUser.objects.get_or_create(username="Alex_PythonDev", email="free1@mail.com", defaults={"role": "freelancer", "rating": 4.8, "hourly_rate": 5000, "skills": "Python, Django, DRF, PostgreSQL", "is_verified": True})
    free2, _ = CustomUser.objects.get_or_create(username="Maria_UI_UX", email="free2@mail.com", defaults={"role": "freelancer", "rating": 4.9, "hourly_rate": 6500, "skills": "Figma, UI/UX, Web Design, Glassmorphism"})

    print("Создаем 7 классных заказов / проектов...")
    projects_data = [
        {"title": "Разработать интернет-магазин автозапчастей", "cat": "Разработка", "desc": "Требуется опытный backend-разработчик для создания платформы 'под ключ'. Обязательна интеграция с платежной системой Kaspi и базой Postgres.", "budget": 450000, "owner": client1},
        {"title": "Сделать редизайн мобильного приложения", "cat": "Дизайн", "desc": "Ищем топ дизайнера! Нужно освежить дизайн UI для приложения по доставке еды. Цвета: темно-зеленый и золотой (premium feel). 20 экранов.", "budget": 250000, "owner": client2},
        {"title": "Настроить сервер и DevOps процессы", "cat": "DevOps", "desc": "Нужно поднять Docker, настроить CI/CD через GitHub Actions для нашего стартапа на DigitalOcean.", "budget": 80000, "owner": client1},
        {"title": "Создать Telegram-бота магазина", "cat": "Бот / Автоматизация", "desc": "Бот должен принимать заказы от пользователей в ТГ, показывать меню и отправлять уведомления в нашу CRM.", "budget": 65000, "owner": client3},
        {"title": "Логотип и фирменный стиль для кофейни", "cat": "Дизайн", "desc": "Разработать брендбук для новой сети. Логотип, паттерны, дизайн стаканчиков и визиток.", "budget": 120000, "owner": client2},
        {"title": "Написать парсер данных недвижимости", "cat": "Скрипты", "desc": "Собрать данные с 3 агрегаторов недвижимости Астаны и упаковать в чистый CSV для аналитиков.", "budget": 40000, "owner": client1},
        {"title": "Провести UX аудит сайта-каталога", "cat": "Аналитика", "desc": "Понять, почему у нас 70% пользователей уходят с корзины. Изучить воронку и дать рекомендации по исправлению интерфейса.", "budget": 50000, "owner": client3},
    ]

    for p_idx, p_data in enumerate(projects_data):
        proj, created = Project.objects.get_or_create(
            title=p_data["title"],
            defaults={
                "category": p_data["cat"],
                "description": p_data["desc"],
                "budget": p_data["budget"],
                "owner": p_data["owner"],
                "status": "open"
            }
        )
        
        # Добавляем парочку откликов от фрилансеров (для живости!)
        if created and p_idx % 2 == 0:
            freelancer = free1 if "Разработка" in proj.category or "Бот" in proj.category else free2
            Proposal.objects.get_or_create(
                project=proj,
                freelancer=freelancer,
                defaults={
                    "message": f"Здравствуйте, {proj.owner.username}! Я уверен, что идеально подхожу для задачи '{proj.title}'. Готов взяться за работу прямо сейчас. Мой рейтинг и навыки это подтверждают.",
                    "price": proj.budget - 5000,
                    "status": "pending"
                }
            )

    print("✅ База данных Фриланс-Платформы успешно оживлена! Добавлено 7 проектов и куча юзеров.")

if __name__ == "__main__":
    run()
