from django.db import models
from django.conf import settings


class WelfareProgram(models.Model):
    PROGRAM_TYPES = [
        ('financial', 'Financial Assistance'),
        ('medical', 'Medical Support'),
        ('education', 'Educational Support'),
        ('emergency', 'Emergency Relief'),
        ('counseling', 'Counseling Services'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=200)
    description = models.TextField()
    program_type = models.CharField(max_length=20, choices=PROGRAM_TYPES)
    eligibility_criteria = models.TextField()
    
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name


class WelfareRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('under_review', 'Under Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    ]
    
    program = models.ForeignKey(WelfareProgram, on_delete=models.CASCADE, related_name='requests')
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='welfare_requests')
    
    reason = models.TextField(help_text='Please explain your situation')
    supporting_documents = models.FileField(upload_to='welfare_docs/', blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.member.get_full_name()} - {self.program.name}"
