"""Configuración de la aplicación Django rescEU-Kit."""

from django.apps import AppConfig


class RescEUAppConfig(AppConfig):
    """Configuración de la app principal de rescEU-Kit."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "app"
    verbose_name = "rescEU-Kit Resiliencia 72h"
