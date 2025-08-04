from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.db import transaction
from .models import Plan, Subscription, ExchangeRate
from .serializers import (
    PlanSerializer, SubscriptionSerializer, ExchangeRateSerializer
)
from django.utils import timezone
from datetime import timedelta
import requests

class SubscribeView(APIView):
    @transaction.atomic
    def post(self, request):
        plan_id = request.data.get('plan_id')
        plan    = get_object_or_404(Plan, id=plan_id)

        # expire any existing active subs
        Subscription.objects.filter(
            user=request.user, status='active'
        ).update(status='expired')

        # compute start and end
        start = timezone.now()
        end   = start + timedelta(days=plan.duration_days)

        # create with both start_date and end_date
        sub = Subscription.objects.create(
            user=request.user,
            plan=plan,
            start_date=start,
            end_date=end,
            status='active'
        )

        return Response(
            SubscriptionSerializer(sub).data,
            status=status.HTTP_201_CREATED
        )
    

# 2) GET /api/subscriptions/
class ListSubscriptionsView(generics.ListAPIView):
    serializer_class = SubscriptionSerializer
    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)

# 3) POST /api/cancel/
class CancelSubscriptionView(APIView):
    def post(self, request):
        sub_id = request.data.get('subscription_id')
        try:
            sub = Subscription.objects.get(id=sub_id, user=request.user, status='active')
        except Subscription.DoesNotExist:
            return Response({'detail':'Not found or not active.'}, status=404)
        sub.status = 'cancelled'
        sub.save()
        return Response({'status':'cancelled'}, status=200)

# 4) GET /api/exchange-rate/
class ExchangeRateAPIView(APIView):
    def get(self, request):
        base   = request.query_params.get('base','USD')
        target = request.query_params.get('target','BDT')
        # real-time fetch
        url  = f'https://api.exchangerate-api.com/v4/latest/{base}'
        data = requests.get(url).json()
        rate = data['rates'].get(target)
        if not rate:
            return Response({'detail':'Rate not found.'}, status=404)

        # log it
        ExchangeRate.objects.create(base_currency=base, target_currency=target, rate=rate)

        return Response({
            'base': base,
            'target': target,
            'rate': rate,
            'timestamp': data.get('date'),
        })
