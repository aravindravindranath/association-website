from django.contrib import admin
from .models import MembershipPlan, Payment, Donation


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'duration_months', 'membership_type', 'is_active']
    list_filter = ['is_active', 'membership_type']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['member', 'payment_type', 'amount', 'payment_method', 'payment_status', 'created_at']
    list_filter = ['payment_type', 'payment_status', 'payment_method', 'created_at']
    search_fields = ['member__username', 'member__email', 'transaction_id']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ['get_donor_name', 'amount', 'donation_type', 'is_anonymous', 'created_at']
    list_filter = ['donation_type', 'is_anonymous', 'is_recurring', 'created_at']
    search_fields = ['donor_name', 'donor_email', 'member__username']
    
    def get_donor_name(self, obj):
        if obj.is_anonymous:
            return 'Anonymous'
        return obj.member.get_full_name() if obj.member else obj.donor_name
    get_donor_name.short_description = 'Donor'
