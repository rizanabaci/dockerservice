import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "service2.settings")

app = Celery("service2")

# Use Redis as broker and backend
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks from installed apps
app.autodiscover_tasks()
