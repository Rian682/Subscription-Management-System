Celery & Redis Setup
====================

This project uses Celery with Redis to run a periodic task that fetches
and logs the USD→BDT exchange rate every 5 minutes.

1. Requirements
   • Redis server installed and running on localhost port 6379
   • In your Python environment: celery, redis, Django, requests

2. Configuration

In SMS/settings.py:
  CELERY_BROKER_URL    = 'redis://localhost:6379/0'
  CELERY_RESULT_BACKEND= 'redis://localhost:6379/1'
  CELERY_TIMEZONE      = 'Asia/Dhaka'
  CELERY_ENABLE_UTC    = False

In SMS/celery.py:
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

3. Running locally

Open four terminals:

  1) Start Redis:
     redis-server

  2) Run Django:
     python manage.py runserver

  3) Start Celery worker:
     celery -A SMS worker --loglevel=info --pool=solo

  4) Start Celery beat scheduler:
     celery -A SMS beat --loglevel=info

That’s it—your background task will now fire every five minutes,
fetch USD→BDT, save it in the database, and prune old entries.
