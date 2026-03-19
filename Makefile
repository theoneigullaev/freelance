.PHONY: run migrate makemigrations shell check test dbshell createsuperuser up down logs pre-commit setup

run:
	python manage.py runserver --settings=config.settings.dev

migrate:
	python manage.py migrate --settings=config.settings.dev

makemigrations:
	python manage.py makemigrations --settings=config.settings.dev

shell:
	python manage.py shell --settings=config.settings.dev

dbshell:
	python manage.py dbshell --settings=config.settings.dev

createsuperuser:
	python manage.py createsuperuser --settings=config.settings.dev

check:
	python manage.py check --settings=config.settings.dev

test:
	pytest

# Docker Commands
up:
	docker-compose up -d --build

down:
	docker-compose down

logs:
	docker-compose logs -f web

# Setup env
setup:
	cp -n .env.example .env || true
	python -m venv venv
	@echo "Run: source venv/bin/activate && pip install -r requirements/dev.txt && pre-commit install"

pre-commit:
	pre-commit run --all-files
