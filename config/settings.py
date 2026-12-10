"""Configuración de Django para rescEU-Kit (desarrollo local y Render)."""

import os
from pathlib import Path
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent

IS_RENDER = bool(os.environ.get("RENDER"))

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    if IS_RENDER:
        raise RuntimeError(
            "Falta la variable de entorno DJANGO_SECRET_KEY en producción."
        )
    SECRET_KEY = "dev-insecure-resceu-kit-local-only-key-change-in-prod"

DEBUG = os.environ.get("DJANGO_DEBUG", "False" if IS_RENDER else "True").lower() in {
    "1",
    "true",
    "yes",
    "on",
}

raw_hosts = os.environ.get("ALLOWED_HOSTS", "127.0.0.1,localhost")
ALLOWED_HOSTS = [host.strip() for host in raw_hosts.split(",") if host.strip()]

render_host = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if render_host and render_host not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(render_host)

raw_csrf = os.environ.get(
    "CSRF_TRUSTED_ORIGINS",
    "http://127.0.0.1:8000,http://localhost:8000",
)
CSRF_TRUSTED_ORIGINS = [
    origin.strip() for origin in raw_csrf.split(",") if origin.strip()
]
if render_host:
    render_origin = f"https://{render_host}"
    if render_origin not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(render_origin)

# Clave Fernet para cifrado RGPD en reposo (debe configurarse en producción).
RESCEU_ENCRYPTION_KEY = os.environ.get("RESCEU_ENCRYPTION_KEY", "")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "app.apps.RescEUAppConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "app.context_processors.resceu_global_context",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# Base de datos: PostgreSQL si DATABASE_URL está definida (Neon requiere SSL); SQLite en local.
database_url = os.environ.get("DATABASE_URL", "").strip()
if database_url:
    es_bd_remota = IS_RENDER or (
        "localhost" not in database_url and "127.0.0.1" not in database_url
    )
    DATABASES = {
        "default": dj_database_url.parse(
            database_url,
            conn_max_age=600,
            ssl_require=es_bd_remota,
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

LANGUAGE_CODE = "es-es"
TIME_ZONE = "Europe/Madrid"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "perfil"
LOGOUT_REDIRECT_URL = "home"

# Cookies y cabeceras seguras en producción
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = "DENY"

# Logging: en Render se usa salida estándar; en local también fichero rotativo.
LOGS_DIR = BASE_DIR / "logs"
if not IS_RENDER:
    LOGS_DIR.mkdir(exist_ok=True)

_LOGGING_HANDLERS = {
    "console": {
        "class": "logging.StreamHandler",
        "formatter": "resceu_std",
        "level": "DEBUG" if DEBUG else "INFO",
    },
}
_ACTIVE_HANDLERS = ["console"]

if not IS_RENDER:
    _LOGGING_HANDLERS["file"] = {
        "class": "logging.handlers.RotatingFileHandler",
        "filename": str(LOGS_DIR / "resceu_sistema.log"),
        "maxBytes": 1_048_576,
        "backupCount": 3,
        "encoding": "utf-8",
        "formatter": "resceu_std",
        "level": "INFO",
    }
    _ACTIVE_HANDLERS.append("file")

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "resceu_std": {
            "format": "[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s",
        },
    },
    "handlers": _LOGGING_HANDLERS,
    "loggers": {
        "rescEU_App": {
            "handlers": _ACTIVE_HANDLERS,
            "level": "DEBUG" if DEBUG else "INFO",
            "propagate": False,
        },
    },
}
