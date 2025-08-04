import requests
from celery import shared_task
from .models import ExchangeRate

@shared_task
def fetch_usd_to_bdt():
    url = 'https://api.exchangerate-api.com/v4/latest/USD'
    data = requests.get(url).json()
    rate = data['rates']['BDT']

    if not rate:
        return
    
    ExchangeRate.objects.create(
        base_currency = 'USD',
        target_currency = 'BDT',
        rate = rate
    )

    to_delete = (
        ExchangeRate.objects
        .order_by('-fetched_at')
        .values_list('id', flat=True)[10:]
    )
    
    if to_delete:
        ExchangeRate.objects.filter(id__in=list(to_delete)).delete()