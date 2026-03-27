from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        DPW = 'dpw', 'DPW Administrator'
        CONTRACTOR = 'contractor', 'Contractor'
        SAFETY = 'safety', 'Safety Representative'
        CONSULTANT = 'consultant', 'Consultant/Engineer'
    
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CONTRACTOR)
    phone_number = models.CharField(max_length=15, blank=True)
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
    
    @property
    def is_dpw(self):
        return self.role == self.Role.DPW
    
    @property
    def is_contractor(self):
        return self.role == self.Role.CONTRACTOR
    
    @property
    def is_safety(self):
        return self.role == self.Role.SAFETY
    
    @property
    def is_consultant(self):
        return self.role == self.Role.CONSULTANT