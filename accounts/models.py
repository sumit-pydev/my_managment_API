from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    GENDER_CHOICES = (
        ("M", "Male"),
        ("F", "Female"),
    )


    # keep username field of AbstractUser — we will still use email as unique field
    full_name = models.CharField(max_length=256, blank=True)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    address = models.TextField(blank=True)

    REQUIRED_FIELDS = ["email"]


    def save(self, *args, **kwargs):
    # Keep Django superuser synced
        if self.is_superuser:
            self.role = "SUPERUSER"
            self.is_staff = True
        elif self.role == "ADMIN":
            self.is_staff = True
        super().save(*args, **kwargs)


    def __str__(self):
        return self.username or self.email
