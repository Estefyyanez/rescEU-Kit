"""Fixtures compartidos para la suite de pruebas pytest de rescEU-Kit."""

from django.contrib.auth.models import User
from django.core.management import call_command
import pytest

from app.models import Kit


@pytest.fixture
def kits_demo(db) -> dict[str, Kit]:
    """Carga los 4 kits de demostración de forma idempotente."""
    call_command("seed_kits")
    return {kit.categoria: kit for kit in Kit.objects.all()}


@pytest.fixture
def usuario_ciudadano(db) -> User:
    """Crea un usuario ciudadano sin privilegios de administración."""
    return User.objects.create_user(
        username="ciudadano_demo",
        password="ClaveSeguraDemo123!",
        is_staff=False,
    )


@pytest.fixture
def usuario_admin(db) -> User:
    """Crea un usuario administrador con permiso staff para Alerta Roja."""
    return User.objects.create_user(
        username="admin_demo",
        password="ClaveAdminDemo123!",
        is_staff=True,
    )
