"""Comando seguro para crear el usuario administrador mediante variables de entorno."""

import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    """Crea un superusuario si ADMIN_USERNAME y ADMIN_PASSWORD están definidos."""

    help = (
        "Crea o actualiza de forma segura un administrador desde variables de "
        "entorno (ADMIN_USERNAME, ADMIN_EMAIL, ADMIN_PASSWORD)."
    )

    def handle(self, *args, **options) -> None:
        """Ejecuta la creación idempotente del administrador sin claves en código."""
        username = os.environ.get("ADMIN_USERNAME", "").strip()
        password = os.environ.get("ADMIN_PASSWORD", "").strip()
        email = os.environ.get("ADMIN_EMAIL", "").strip()

        if not username or not password:
            self.stdout.write(
                "ADMIN_USERNAME o ADMIN_PASSWORD no definidos; se omite ensure_admin."
            )
            return

        user_model = get_user_model()
        usuario, creado = user_model.objects.get_or_create(
            username=username,
            defaults={
                "email": email,
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if not creado:
            usuario.is_staff = True
            usuario.is_superuser = True
            if email:
                usuario.email = email
        usuario.set_password(password)
        usuario.save()

        estado = "creado" if creado else "actualizado"
        self.stdout.write(
            self.style.SUCCESS(f"Usuario administrador '{username}' {estado}.")
        )
