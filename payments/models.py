from django.db import models
from django.conf import settings
from decimal import Decimal


class MembershipPlan(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_months = models.PositiveIntegerField(help_text='Duration in months')
    membership_type = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - ${self.price}"


class Payment(models.Model):
    PAYMENT_TYPES = [
        ('membership', 'Membership Fee'),
        ('donation', 'Donation'),
        ('event', 'Event Fee'),
        ('other', 'Other'),
    ]
    
    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]
    
    PAYMENT_METHODS = [
        ('stripe', 'Stripe'),
        ('paypal', 'PayPal'),
        ('cash', 'Cash'),
        ('check', 'Check'),
        ('bank_transfer', 'Bank Transfer'),
    ]
    
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payments')
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='pending')
    
    stripe_payment_intent_id = models.CharField(max_length=200, blank=True)
    transaction_id = models.CharField(max_length=200, blank=True)
    
    description = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    
    membership_plan = models.ForeignKey(MembershipPlan, on_delete=models.SET_NULL, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.member.get_full_name()} - ${self.amount} ({self.payment_type})"


class Donation(models.Model):
    DONATION_TYPES = [
        ('general', 'General Fund'),
        ('welfare', 'Welfare Fund'),
        ('events', 'Events Fund'),
        ('building', 'Building Fund'),
        ('education', 'Education Fund'),
    ]
    
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='donations', null=True, blank=True)
    donor_name = models.CharField(max_length=200, help_text='For anonymous or non-member donations')
    donor_email = models.EmailField(blank=True)
    
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    donation_type = models.CharField(max_length=20, choices=DONATION_TYPES, default='general')
    
    is_anonymous = models.BooleanField(default=False)
    is_recurring = models.BooleanField(default=False)
    
    message = models.TextField(blank=True)
    
    payment = models.OneToOneField(Payment, on_delete=models.SET_NULL, null=True, blank=True, related_name='donation_detail')
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        donor = self.donor_name if self.is_anonymous else (self.member.get_full_name() if self.member else self.donor_name)
        return f"{donor} - ${self.amount}"
