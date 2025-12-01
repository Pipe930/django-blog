from pathlib import Path
from os.path import join
from environ import Env

env = Env()

BASE_DIR = Path(__file__).resolve().parent.parent

Env.read_env(join(BASE_DIR, '.env'))

SECRET_KEY = env("SECRET_KEY")

DEBUG = bool(env("DEBUG"))

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'apps.users.apps.UsersConfig',
    'apps.common.apps.CommonConfig',
    'apps.authusers.apps.AuthusersConfig',
    'apps.posts.apps.PostsConfig',
    'sweetify',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            join(BASE_DIR, 'templates')
        ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'

SQLITE = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

POSTGRESQL = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': env("NAME_DATABASE"),
        'USER': env("USERNAME_DATABASE"),
        'PASSWORD': env("PASSWORD_DATABASE"),
        'HOST': env("HOST_DATABASE"),
        'PORT': int(env("PORT_DATABASE"))
    }
}

MYSQL = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': env("NAME_DATABASE"),
        'USER': env("USERNAME_DATABASE"),
        'PASSWORD': env("PASSWORD_DATABASE"),
        'HOST': env("HOST_DATABASE"),
        'PORT': int(env("PORT_DATABASE"))
    }
}


DATABASES = POSTGRESQL

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


LANGUAGE_CODE = 'es-cl'

TIME_ZONE = 'America/Santiago'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'

STATICFILES_DIRS = [
    join(BASE_DIR, 'static')
]

MEDIA_URL = '/media/'
MEDIA_ROOT = join(BASE_DIR, 'static/media/')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

AUTH_USER_MODEL = 'users.User'

LOGIN_URL = '/auth/login'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

SWEETIFY_SWEETALERT_LIBRARY = 'sweetalert2'
