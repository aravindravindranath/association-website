from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('membership-plans/', views.membership_plans, name='membership_plans'),
    path('history/', views.payment_history, name='history'),
    path('membership/<int:plan_id>/pay/', views.initiate_membership_payment, name='pay_membership'),
    path('donate/', views.donate, name='donate'),
]
