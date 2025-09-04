from django.db import models

class Employee(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    company_name = models.CharField(max_length=200)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    employee_code = models.CharField(max_length=50, unique=True)
    profile_image = models.ImageField(upload_to='employee_profiles/', blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.employee_code})"
