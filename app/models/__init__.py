# app/models/__init__.py
# Import models so they are registered on module import (important for Alembic/autogenerate and SQLAlchemy mapper setup)
from . import user, task  # noqa: F401
