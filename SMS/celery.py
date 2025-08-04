import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SMS.settings')

app = Celery('SMS')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'fetch-usd-to-bdt-every-10-minutes': {
        'task': 'core.tasks.fetch_usd_to_bdt',
        'schedule': 300.0,
    },
}
