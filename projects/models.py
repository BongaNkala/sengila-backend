from django.db import models
from django.conf import settings

class Project(models.Model):
    class Status(models.TextChoices):
        PLANNING = 'planning', 'Planning'
        ACTIVE = 'active', 'Active'
        ON_HOLD = 'on_hold', 'On Hold'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'
    
    class HealthStatus(models.TextChoices):
        GREEN = 'green', 'Green - On Track'
        YELLOW = 'yellow', 'Yellow - At Risk'
        RED = 'red', 'Red - Critical'
    
    project_code = models.CharField(max_length=50, unique=True)
    school_name = models.CharField(max_length=200)
    location = models.TextField()
    description = models.TextField(blank=True)
    budget = models.DecimalField(max_digits=15, decimal_places=2)
    current_expenditure = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    start_date = models.DateField()
    end_date = models.DateField()
    actual_completion_date = models.DateField(null=True, blank=True)
    contractor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='contractor_projects',
        limit_choices_to={'role': 'contractor'},
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLANNING)
    health_status = models.CharField(max_length=10, choices=HealthStatus.choices, default=HealthStatus.GREEN)
    overall_compliance = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    overall_progress = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.PROTECT, 
        related_name='created_projects', 
        null=True
    )
    
    def __str__(self):
        return f"{self.project_code} - {self.school_name}"