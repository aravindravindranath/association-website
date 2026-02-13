from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import Payment, MembershipPlan, Donation
import stripe

stripe.api_key = settings.STRIPE_SECRET_KEY


@login_required
def membership_plans(request):
    plans = MembershipPlan.objects.filter(is_active=True)
    return render(request, 'payments/membership_plans.html', {'plans': plans})


@login_required
def payment_history(request):
    payments = Payment.objects.filter(member=request.user)
    return render(request, 'payments/history.html', {'payments': payments})


@login_required
def initiate_membership_payment(request, plan_id):
    plan = get_object_or_404(MembershipPlan, pk=plan_id, is_active=True)
    
    if request.method == 'POST':
        # Create payment record
        payment = Payment.objects.create(
            member=request.user,
            payment_type='membership',
            amount=plan.price,
            payment_method='stripe',
            description=f'Membership: {plan.name}',
            membership_plan=plan
        )
        
        # In production, integrate with Stripe
        # For now, mark as completed (you'll add Stripe integration)
        payment.payment_status = 'completed'
        payment.save()
        
        messages.success(request, 'Payment processed successfully!')
        return redirect('payments:history')
    
    return render(request, 'payments/checkout.html', {'plan': plan})


def donate(request):
    if request.method == 'POST':
        amount = request.POST.get('amount')
        donation_type = request.POST.get('donation_type', 'general')
        is_anonymous = request.POST.get('is_anonymous') == 'on'
        message = request.POST.get('message', '')
        
        donation = Donation.objects.create(
            member=request.user if request.user.is_authenticated else None,
            donor_name=request.user.get_full_name() if request.user.is_authenticated else request.POST.get('donor_name'),
            donor_email=request.user.email if request.user.is_authenticated else request.POST.get('donor_email'),
            amount=amount,
            donation_type=donation_type,
            is_anonymous=is_anonymous,
            message=message
        )
        
        messages.success(request, 'Thank you for your generous donation!')
        return redirect('home')
    
    return render(request, 'payments/donate.html')
