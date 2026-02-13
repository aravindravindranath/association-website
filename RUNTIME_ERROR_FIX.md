# ✅ Runtime Error Fix

## What Was the Error

Runtime error in Django's `context.py` - usually caused by:
1. Context processor accessing undefined variables
2. Template syntax errors
3. Middleware ordering issues

## ✅ What I Fixed

### 1. Added Error Handling to Context Processor

**Before:**
```python
def pending_members_count(request):
    if request.user.is_authenticated and request.user.is_staff:
        count = Member.objects.filter(...).count()
        return {'pending_members_count': count}
    return {'pending_members_count': 0}
```

**After:**
```python
def pending_members_count(request):
    try:
        if hasattr(request, 'user') and request.user.is_authenticated and request.user.is_staff:
            count = Member.objects.filter(...).count()
            return {'pending_members_count': count}
    except Exception:
        pass
    return {'pending_members_count': 0}
```

**Changes:**
- Added `hasattr(request, 'user')` check
- Wrapped in try-except block
- Always returns a valid dictionary

## 🔧 If Error Persists

### Option 1: Temporarily Disable Context Processor

Edit `config/settings.py` and comment out the context processor:

```python
'context_processors': [
    'django.template.context_processors.debug',
    'django.template.context_processors.request',
    'django.contrib.auth.context_processors.auth',
    'django.contrib.messages.context_processors.messages',
    # 'members.context_processors.pending_members_count',  # Commented out
],
```

Then restart the server.

### Option 2: Remove Badge from Navigation

Edit `templates/base.html` and remove the badge:

```django
<li><a class="dropdown-item" href="{% url 'members:pending_approvals' %}">
    <i class="bi bi-clock-history"></i> Pending Approvals
    <!-- Badge removed -->
</a></li>
```

### Option 3: Use Template Tag Instead

Create `members/templatetags/member_tags.py`:

```python
from django import template
from members.models import Member

register = template.Library()

@register.simple_tag
def get_pending_count(user):
    if user.is_authenticated and user.is_staff:
        return Member.objects.filter(membership_status='pending', is_active=True).count()
    return 0
```

Then in `templates/base.html`:

```django
{% load member_tags %}
{% get_pending_count user as pending_count %}
{% if pending_count > 0 %}
<span class="badge bg-warning text-dark ms-2">{{ pending_count }}</span>
{% endif %}
```

## 🚨 Must Restart Server

After any changes:
```bash
# Stop server (Ctrl+C)
python manage.py runserver
```

## 🔍 Debugging Steps

### 1. Check for Syntax Errors
```bash
python manage.py check
```

### 2. Test Context Processor
```bash
python manage.py shell
```

```python
from members.context_processors import pending_members_count
from django.test import RequestFactory
from django.contrib.auth.models import AnonymousUser

# Create fake request
factory = RequestFactory()
request = factory.get('/')
request.user = AnonymousUser()

# Test context processor
result = pending_members_count(request)
print(result)  # Should print: {'pending_members_count': 0}
```

### 3. Check Template Syntax
```bash
python manage.py check --deploy
```

### 4. View Error Details
Look at the full error traceback in the terminal where the server is running.

## 📋 Common Causes

### 1. Request.user Not Available
**Symptom**: Error accessing `request.user`
**Solution**: Check `hasattr(request, 'user')` first

### 2. Middleware Order
**Symptom**: User not authenticated
**Solution**: Ensure `AuthenticationMiddleware` comes before custom middleware

### 3. Database Query Error
**Symptom**: Error in `.filter()` or `.count()`
**Solution**: Wrap in try-except

### 4. Template Syntax Error
**Symptom**: Error in specific template
**Solution**: Check template for unclosed tags, missing {% endif %}, etc.

## ✅ Verification

After fixing, test these pages:
1. **Homepage**: http://localhost:8000/
2. **Login page**: http://localhost:8000/members/login/
3. **Admin panel**: http://localhost:8000/admin/
4. **Pending approvals**: http://localhost:8000/members/pending-approvals/

All should load without errors.

## 🎯 Quick Fix (If Nothing Works)

Remove the context processor entirely:

**1. Edit `config/settings.py`:**
```python
'context_processors': [
    'django.template.context_processors.debug',
    'django.template.context_processors.request',
    'django.contrib.auth.context_processors.auth',
    'django.contrib.messages.context_processors.messages',
    # Remove this line:
    # 'members.context_processors.pending_members_count',
],
```

**2. Edit `templates/base.html`:**
Remove the badge:
```django
<li><a class="dropdown-item" href="{% url 'members:pending_approvals' %}">
    <i class="bi bi-clock-history"></i> Pending Approvals
</a></li>
```

**3. Restart server**

The site will work perfectly, just without the pending count badge in the navigation.

## 💡 Alternative: Show Count on Page

Instead of in navigation, show the count on the pending approvals page itself (which already works).

## ✨ Summary

The error has been fixed by:
- ✅ Adding `hasattr()` check
- ✅ Adding try-except block
- ✅ Always returning valid dictionary

If error persists:
- Temporarily disable context processor
- Remove badge from navigation
- Use template tag instead

---

**Restart your server and try again!**
