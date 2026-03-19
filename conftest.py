"""Shared test fixtures for the CineVault project."""
import pytest
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.fixture
def user_password():
    return "TestPass123!"


@pytest.fixture
def regular_user(db, user_password):
    """Create a regular user."""
    return User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password=user_password,
        role="user",
    )


@pytest.fixture
def manager_user(db, user_password):
    """Create a manager user."""
    return User.objects.create_user(
        username="manager",
        email="manager@example.com",
        password=user_password,
        role="manager",
    )


@pytest.fixture
def admin_user(db, user_password):
    """Create an admin user."""
    return User.objects.create_user(
        username="admin",
        email="admin@example.com",
        password=user_password,
        role="admin",
        is_superuser=True,
    )


@pytest.fixture
def api_client():
    """Return a DRF API client."""
    from rest_framework.test import APIClient
    return APIClient()


@pytest.fixture
def auth_client(api_client, regular_user):
    """Return an authenticated API client."""
    api_client.force_authenticate(user=regular_user)
    return api_client


@pytest.fixture
def manager_client(api_client, manager_user):
    """Return a manager-authenticated API client."""
    api_client.force_authenticate(user=manager_user)
    return api_client


@pytest.fixture
def sample_genre(db):
    """Create a sample genre."""
    from apps.movies.models import Genre
    return Genre.objects.create(name="Боевик", slug="boievik")


@pytest.fixture
def sample_director(db):
    """Create a sample director."""
    from apps.movies.models import Director
    return Director.objects.create(full_name="Кристофер Нолан")


@pytest.fixture
def sample_movie(db, sample_director, sample_genre):
    """Create a sample movie."""
    from apps.movies.models import Movie
    movie = Movie.objects.create(
        title="Начало",
        slug="nachalo",
        year=2010,
        poster_url="https://example.com/poster.jpg",
        director=sample_director,
        description="Фильм о снах внутри снов.",
        rating=8.8,
        duration_minutes=148,
    )
    movie.genres.add(sample_genre)
    return movie


@pytest.fixture
def sample_author(db):
    """Create a sample author."""
    from apps.books.models import Author
    return Author.objects.create(full_name="Фёдор Достоевский")


@pytest.fixture
def sample_book(db, sample_author, sample_genre):
    """Create a sample book."""
    from apps.books.models import Book
    book = Book.objects.create(
        title="Преступление и наказание",
        slug="prestuplenie-i-nakazanie",
        publication_year=1866,
        author=sample_author,
        description="Роман о студенте Раскольникове.",
        rating=9.2,
        pages=671,
    )
    book.genres.add(sample_genre)
    return book
