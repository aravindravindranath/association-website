# Switch to Python 3.11 - Complete Guide

## Why Switch?

You're currently using **Python 3.14.2**, which has compatibility issues with Django 5.0.14. The error you're seeing:

```
'super' object has no attribute 'dicts' and no __dict__ for setting new attributes
```

This happens because Django's UserAdmin wasn't designed for Python 3.14's changes.

**Good News**: You have **Python 3.11** installed, which is fully compatible with Django 5.0!

## Automated Switch (Recommended)

Run the automated script:

```cmd
switch_to_python311.bat
```

This will:
1. Backup your current virtual environment (venv → venv_backup_314)
2. Create new virtual environment with Python 3.11
3. Install all requirements
4. Verify the switch

## Manual Switch (If Script Fails)

### Step 1: Backup Current Environment

```cmd
cd C:\Users\I816596\OneDrive - SAP SE\Kiro\association_website
ren venv venv_backup_314
```

### Step 2: Create New Virtual Environment

```cmd
py -3.11 -m venv venv
```

### Step 3: Activate New Environment

```cmd
venv\Scripts\activate
```

### Step 4: Upgrade pip

```cmd
python -m pip install --upgrade pip
```

### Step 5: Install Requirements

```cmd
pip install -r requirements.txt
```

### Step 6: Verify Python Version

```cmd
python --version
```

Should show: `Python 3.11.x`

## After Switching

### 1. Run Migrations (Just to be safe)

```cmd
python manage.py migrate
```

### 2. Start Server

```cmd
python manage.py runserver
```

### 3. Test Admin Panel

Visit: http://localhost:8000/admin/members/member/

The error should be gone!

## Optional: Restore Full UserAdmin

After switching to Python 3.11, you can optionally restore the full UserAdmin functionality if you want the advanced features.

### Current Admin (Simple ModelAdmin)

Works with both Python 3.11 and 3.14, provides:
- List view with all members
- Search and filter
- Edit member details
- Bulk activate/deactivate actions

### Full UserAdmin (Advanced)

Only works with Python 3.11 and below, provides:
- Everything above, plus:
- Built-in password change form
- Better permissions interface
- User groups management

To restore UserAdmin, replace `members/admin.py` with:

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Member


@admin.register(Member)
class MemberAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'membership_type', 'membership_status', 'is_active')
    list_filter = ('membership_type', 'membership_status', 'is_staff', 'is_active', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-created_at',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Membership Information', {
            'fields': ('membership_type', 'membership_status', 'membership_start_date', 'membership_expiry_date')
        }),
        ('Personal Information', {
            'fields': ('phone', 'date_of_birth', 'profile_picture', 'address', 'city', 'state', 'zip_code', 'country')
        }),
        ('Emergency Contact', {
            'fields': ('emergency_contact_name', 'emergency_contact_phone')
        }),
        ('Additional Information', {
            'fields': ('bio', 'skills', 'interests')
        }),
        ('Preferences', {
            'fields': ('receive_newsletter', 'receive_event_notifications')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Membership Information', {
            'fields': ('membership_type', 'membership_status')
        }),
    )
```

## Troubleshooting

### Error: "No module named 'django'"

Your virtual environment isn't activated. Run:

```cmd
venv\Scripts\activate
```

### Error: "pip: command not found"

Upgrade pip:

```cmd
python -m pip install --upgrade pip
```

### Error: Still getting 'super' object error

1. Make sure you're using the new venv (check `python --version`)
2. Clear Python cache:
   ```cmd
   for /d /r . %d in (__pycache__) do @if exist "%d" rd /s /q "%d"
   ```
3. Restart server

### Want to Go Back to Python 3.14?

```cmd
rmdir /s /q venv
ren venv_backup_314 venv
venv\Scripts\activate
```

## Verification Checklist

After switching, verify:
- [ ] `python --version` shows Python 3.11.x
- [ ] Server starts without errors
- [ ] Can access http://localhost:8000/admin/members/member/
- [ ] Can view list of members
- [ ] Can edit a member
- [ ] No AttributeError

## Summary

**Current**: Python 3.14.2 → Django compatibility issues
**Solution**: Switch to Python 3.11 → Full compatibility
**Time**: ~5 minutes
**Risk**: Low (backup created automatically)

Run `switch_to_python311.bat` to get started!
