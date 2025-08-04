from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.db import transaction
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from datetime import timedelta
from .models import ExchangeRate, Subscription, Plan

def index(request):
    return render(request, 'core/index.html')

def plans(request):
    return render(request, 'core/plans.html')

def latest_rates(request):
    rates = ExchangeRate.objects.all()[:10]
    return render(request, 'core/rate.html', {
        'rates': rates
    })

def subscribers_list(request):
    subs = Subscription.objects.select_related('user','plan').order_by('-start_date')[:10]
    return render(request, 'core/subscribers.html', {'subs': subs})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'core/register.html', {
        'form': form
    })


@login_required(login_url='login')
@transaction.atomic
def confirmation(request, plan_id):
    plan = get_object_or_404(Plan, id=plan_id)

    existing = Subscription.objects.filter(user=request.user, status='active').first()

    if request.method == 'POST':
        
        Subscription.objects.filter(
            user=request.user, status='active'
        ).update(status='expired')

        start = timezone.now()
        end   = start + timedelta(days=plan.duration_days)

        Subscription.objects.create(
            user=request.user,
            plan=plan,
            start_date=start,
            end_date=end,
            status='active'
        )
        return redirect('my_subscription')
    

    if request.method == 'POST' and existing:
        return render(request, 'core/confirmation.html', {
            'plan': plan,
            'already': existing.plan,
        })
    
    if existing:
        return render(request, 'core/confirmation.html', {
            'plan': plan,
            'already': existing.plan,
        })

    return render(request, 'core/confirmation.html', {'plan': plan})


@login_required
def my_subscription(request):
    sub = (
        Subscription.objects
        .filter(user=request.user)
        .order_by('-start_date').first())
    
    days_left = None
    if sub:
        now = timezone.now()
        delta = sub.end_date - now
        days_left = max(delta.days, 0)
    
    return render(request, 'core/my_subscription.html', {
        'sub': sub,
        'days_left': days_left,
    })


@login_required
def cancel_subscription(request, subscription_id):
    if request.method == 'POST':
        sub = get_object_or_404(
            Subscription, id=subscription_id, user=request.user
        )
        sub.status = 'cancelled'
        sub.save()
    return redirect('index')  
