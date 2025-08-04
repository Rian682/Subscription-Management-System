from django.urls import path
from .views import latest_rates, subscribers_list, confirmation, my_subscription, cancel_subscription
from .api import SubscribeView, ListSubscriptionsView, CancelSubscriptionView, ExchangeRateAPIView

urlpatterns = [
    path('rates/', latest_rates, name='latest_rates'),
    path('subscribers/', subscribers_list, name='subscribers_list'),
    path('plans/<int:plan_id>/', confirmation, name='confirmation'),
    path('my-subscription/', my_subscription, name='my_subscription'),
    path('subscriptions/cancel/<int:subscription_id>/', cancel_subscription, name='cancel_subscription'),

    path('api/subscribe/', SubscribeView.as_view(), name='api_subscribe'),
    path('api/subscriptions/', ListSubscriptionsView.as_view(), name='api_subscriptions'),
    path('api/cancel/', CancelSubscriptionView.as_view(), name='api_cancel'),
    path('api/exchange-rate/', ExchangeRateAPIView.as_view(), name='api_exchange_rate'),

]
