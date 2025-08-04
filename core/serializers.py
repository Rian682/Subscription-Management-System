from rest_framework import serializers
from .models import Plan, Subscription, ExchangeRate

class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Plan
        fields = ['id','name','price','duration_days']

class SubscriptionSerializer(serializers.ModelSerializer):
    plan = PlanSerializer(read_only=True)

    class Meta:
        model            = Subscription
        fields           = ['id','plan','plan_id','start_date','end_date','status']
        read_only_fields = ['start_date','end_date','status']


class ExchangeRateSerializer(serializers.ModelSerializer):
    class Meta:
        model  = ExchangeRate
        fields = ['base_currency','target_currency','rate','fetched_at']
