from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.Model):
    name = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    roles = models.ManyToManyField(Role, blank=True)

    DEPARTMENT_CHOICES = [
        ('hr', 'HR'),
        ('it', 'IT'),
        ('marketing', 'Marketing'),
        ('account', 'Account'),
        ('procurement','Procurement'),
    ]
    department = models.CharField(max_length=20, choices=DEPARTMENT_CHOICES, default='it')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

