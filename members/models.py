from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Member(AbstractUser):
    MEMBERSHIP_TYPES = [
        ('individual', 'Individual'),
        ('family', 'Family'),
        ('student', 'Student'),
        ('senior', 'Senior'),
        ('lifetime', 'Lifetime'),
    ]
    
    MEMBERSHIP_STATUS = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('pending', 'Pending'),
        ('expired', 'Expired'),
    ]
    
    phone = PhoneNumberField(blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    zip_code = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=100, default='USA')
    
    date_of_birth = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    
    membership_type = models.CharField(max_length=20, choices=MEMBERSHIP_TYPES, default='individual')
    membership_status = models.CharField(max_length=20, choices=MEMBERSHIP_STATUS, default='pending')
    membership_start_date = models.DateField(null=True, blank=True)
    membership_expiry_date = models.DateField(null=True, blank=True)
    
    emergency_contact_name = models.CharField(max_length=200, blank=True)
    emergency_contact_phone = PhoneNumberField(blank=True)
    
    bio = models.TextField(blank=True, help_text='Tell us about yourself')
    skills = models.TextField(blank=True, help_text='Skills you can contribute to the community')
    interests = models.TextField(blank=True, help_text='Your interests and hobbies')
    
    receive_newsletter = models.BooleanField(default=True)
    receive_event_notifications = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.username})"
    
    @property
    def is_membership_active(self):
        return self.membership_status == 'active'
