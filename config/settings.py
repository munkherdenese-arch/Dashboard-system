"""
Django settings for config project.
"""

from pathlib import Path
import os

# Төслийн үндсэн хавтас
BASE_DIR = Path(__file__).resolve().parent.parent

# Аюулгүй байдлын түлхүүр
SECRET_KEY = 'django-insecure-s3%r07^t*jvf3g)nc3iz@p$2_%ehyc9^+owg*uddceropzubq2'

# Debug горим (Хөгжүүлэлтийн явцад True байна)
DEBUG = True

ALLOWED_HOSTS = []

# Аппликейшнүүд
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Чиний апп
    'dashboards',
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

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'], # templates хавтас харах хаяг
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# Өгөгдлийн сан (PostgreSQL)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'dashboard_db',
        'USER': 'postgres',
        'PASSWORD': '5055', # Чиний PostgreSQL нууц үг
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}

# Нууц үгийн шалгалт
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Хэл болон цагийн бүс
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Ulaanbaatar' # Улаанбаатарын цаг
USE_I18N = True
USE_TZ = True

# Статик файлууд (CSS, JS)
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Медиа файлууд (Excel templates, Uploads)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# --- AUTHENTICATION SETTINGS (REDIRECT АЛДААГ ЗАСАХ ХЭСЭГ) ---

# Нэвтрээгүй хэрэглэгч хамгаалалттай хуудас руу орвол очих хаяг
LOGIN_URL = 'login' 

# Нэвтэрсний дараа шууд нүүр хуудас ('home') руу шилжинэ
LOGIN_REDIRECT_URL = 'home'

# Системээс гарсны дараа нэвтрэх хуудас руу шилжинэ
LOGOUT_REDIRECT_URL = 'login'

# Өгөгдлийн сангийн ID төрөл
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'