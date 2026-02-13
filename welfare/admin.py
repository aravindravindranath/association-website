from django.contrib import admin
from .models import WelfareProgram, WelfareRequest


@admin.register(WelfareProgram)
class WelfareProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'program_type', 'is_active', 'created_at']
    list_filter = ['program_type', 'is_active']
    search_fields = ['name', 'description']


@admin.register(WelfareRequest)
class WelfareRequestAdmin(admin.ModelAdmin):
    list_display = ['member', 'program', 'status', 'created_at']
    list_filter = ['status', 'program', 'created_at']
    search_fields = ['member__username', 'member__email', 'program__name']
    readonly_fields = ['created_at', 'updated_at']
