from django.db import models
from django.conf import settings


class NewsArticle(models.Model):
    CATEGORY_CHOICES = [
        ('announcement', 'Announcement'),
        ('event', 'Event News'),
        ('community', 'Community News'),
        ('achievement', 'Achievement'),
        ('general', 'General'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    excerpt = models.TextField(max_length=300, help_text='Brief summary')
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general')
    featured_image = models.ImageField(upload_to='news/', blank=True, null=True)
    
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='articles')
    
    is_published = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    
    published_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-published_at']
    
    def __str__(self):
        return self.title
