from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username


class Resident(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class RawReading(models.Model):
    resident = models.ForeignKey(Resident, on_delete=models.CASCADE, related_name='raw_readings')
    reading_type = models.CharField(max_length=50)  # e.g., 'heart_rate', 'temperature'
    value = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    device_id = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.resident} - {self.reading_type}: {self.value}"


class CleanedReading(models.Model):
    raw_reading = models.OneToOneField(RawReading, on_delete=models.CASCADE)
    cleaned_value = models.FloatField()
    is_valid = models.BooleanField(default=True)
    processed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cleaned: {self.cleaned_value}"


class Alert(models.Model):
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    
    resident = models.ForeignKey(Resident, on_delete=models.CASCADE, related_name='alerts')
    reading = models.ForeignKey(CleanedReading, on_delete=models.SET_NULL, null=True)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Alert ({self.severity}): {self.resident}"