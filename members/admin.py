from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    """Simple admin configuration that works with Python 3.14"""
    
    list_display = ('username', 'email', 'first_name', 'last_name', 'membership_type', 'membership_status', 'get_registered_date', 'is_active')
    list_filter = ('membership_type', 'membership_status', 'is_staff', 'is_active', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-created_at',)
    
    # Custom method to display registration date
    def get_registered_date(self, obj):
        return obj.created_at.strftime('%Y-%m-%d')
    get_registered_date.short_description = 'Registered'
    get_registered_date.admin_order_field = 'created_at'
    
    # Fields to display when editing a member
    fields = (
        'username',
        'password',
        'first_name',
        'last_name',
        'email',
        'phone',
        'date_of_birth',
        'profile_picture',
        'address',
        'city',
        'state',
        'zip_code',
        'country',
        'membership_type',
        'membership_status',
        'membership_start_date',
        'membership_expiry_date',
        'emergency_contact_name',
        'emergency_contact_phone',
        'bio',
        'skills',
        'interests',
        'receive_newsletter',
        'receive_event_notifications',
        'is_active',
        'is_staff',
        'is_superuser',
        'groups',
        'user_permissions',
        'last_login',
        'date_joined',
    )
    
    readonly_fields = ('last_login', 'date_joined')
    
    # Enable filtering in the sidebar
    list_per_page = 25
    
    # Actions
    actions = ['activate_members', 'deactivate_members']
    
    def activate_members(self, request, queryset):
        """Activate selected members"""
        from django.utils import timezone
        updated = queryset.update(
            membership_status='active',
            membership_start_date=timezone.now().date()
        )
        self.message_user(request, f'{updated} member(s) activated successfully.')
    activate_members.short_description = 'Activate selected members'
    
    def deactivate_members(self, request, queryset):
        """Deactivate selected members"""
        updated = queryset.update(membership_status='inactive')
        self.message_user(request, f'{updated} member(s) deactivated.')
    deactivate_members.short_description = 'Deactivate selected members'
