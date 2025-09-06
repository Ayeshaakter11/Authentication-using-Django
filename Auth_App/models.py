from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUserModel(AbstractUser):

    fullname = models.CharField(max_length=200, null=True, blank=True)
    user_type = models.CharField(choices={
        ('admin', 'admin'),
        ('recruiter', 'recruiter'),
        ('jobseeker', 'jobseeker'),
    }, max_length=150, null=True, blank= True)

    phone = models.CharField(max_length=20, null=True, blank=True)
