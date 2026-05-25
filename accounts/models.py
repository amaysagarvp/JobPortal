from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('worker', 'Worker'),
        ('employer', 'Employer'),
    )
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='worker')
    mobile = models.CharField(max_length=15, unique=True)
    profile_photo = models.ImageField(upload_to='profiles/', null=True, blank=True)
    location = models.CharField(max_length=200, blank=True)
    is_approved = models.BooleanField(default=False)
    
    # Worker specific fields
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    experience_years = models.IntegerField(default=0)
    
    # Employer specific fields
    company_name = models.CharField(max_length=200, blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.role})"