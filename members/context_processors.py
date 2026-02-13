from .models import Member


def pending_members_count(request):
    """Add pending members count to template context for admin users"""
    try:
        if hasattr(request, 'user') and request.user.is_authenticated and request.user.is_staff:
            count = Member.objects.filter(membership_status='pending', is_active=True).count()
            return {'pending_members_count': count}
    except Exception:
        pass
    return {'pending_members_count': 0}
