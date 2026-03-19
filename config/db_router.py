"""
Database Router for CineVault.

All Django ORM models go to PostgreSQL (default database).
MongoDB is accessed directly via pymongo (apps.core.mongo), not through Django ORM.
"""


class DefaultRouter:
    """
    Route all Django models to the 'default' database (PostgreSQL/SQLite).
    MongoDB collections are not managed by Django ORM.
    """

    PG_APPS = {
        "users", "movies", "books", "reviews",
        "favorites", "cinema", "bookings",
        # Django built-in apps
        "auth", "contenttypes", "sessions", "admin",
        "token_blacklist",
    }

    def db_for_read(self, model, **hints):
        return "default"

    def db_for_write(self, model, **hints):
        return "default"

    def allow_relation(self, obj1, obj2, **hints):
        return True

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        return db == "default"
