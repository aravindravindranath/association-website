from django.contrib import admin
from .models import Event, EventRegistration


class EventRegistrationInline(admin.TabularInline):
    model = EventRegistration
    extra = 0
    readonly_fields = ['registered_at']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'start_date', 'location', 'attendee_count', 'is_published']
    list_filter = ['event_type', 'is_published', 'is_members_only', 'start_date']
    search_fields = ['title', 'description', 'location']
    inlines = [EventRegistrationInline]
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ['member', 'event', 'status', 'guests', 'registered_at']
    list_filter = ['status', 'event']
    search_fields = ['member__username', 'member__email', 'event__title']
