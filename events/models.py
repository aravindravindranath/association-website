from django.db import models
from django.conf import settings


class Event(models.Model):
    EVENT_TYPES = [
        ('religious', 'Religious'),
        ('cultural', 'Cultural'),
        ('social', 'Social'),
        ('educational', 'Educational'),
        ('fundraising', 'Fundraising'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    
    location = models.CharField(max_length=300)
    address = models.TextField(blank=True)
    
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    
    max_attendees = models.PositiveIntegerField(null=True, blank=True, help_text='Leave blank for unlimited')
    registration_required = models.BooleanField(default=True)
    registration_deadline = models.DateTimeField(null=True, blank=True)
    
    is_members_only = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='created_events')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-start_date']
    
    def __str__(self):
        return self.title
    
    @property
    def is_full(self):
        if self.max_attendees:
            return self.registrations.filter(status='confirmed').count() >= self.max_attendees
        return False
    
    @property
    def attendee_count(self):
        return self.registrations.filter(status='confirmed').count()


class EventRegistration(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('waitlist', 'Waitlist'),
    ]
    
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='event_registrations')
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    guests = models.PositiveIntegerField(default=0)
    notes = models.TextField(blank=True)
    
    registered_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['event', 'member']
        ordering = ['-registered_at']
    
    def __str__(self):
        return f"{self.member.get_full_name()} - {self.event.title}"
