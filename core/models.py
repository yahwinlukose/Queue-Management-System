from django.db import models
from django.utils import timezone
class Hospital(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return self.name
# Specialization table (e.g. Cardiology, Ortho)
class Specialization(models.Model):
    hospital = models.ForeignKey(
        Hospital,
        on_delete=models.CASCADE,
        related_name='specializations'
    )
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.hospital.name}"
# Doctor table
class Doctor(models.Model):
    hospital = models.ForeignKey(
        Hospital,
        on_delete=models.CASCADE,
        related_name='doctors'
    )
    specialization = models.ForeignKey(
        Specialization,
        on_delete=models.CASCADE,
        related_name='doctors'
    )
    name = models.CharField(max_length=100)
    avg_consult_time = models.PositiveIntegerField(
        help_text="Average consultation time in minutes"
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization.name})"




# Token / Queue table
class Token(models.Model):
    STATUS_CHOICES = [
        ('WAITING', 'Waiting'),
        ('SERVING', 'Serving'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='tokens'
    )
    token_number = models.PositiveIntegerField()
    date = models.DateField(default=timezone.now)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='WAITING'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('doctor', 'token_number', 'date')

    def __str__(self):
        return f"Token {self.token_number} - Dr. {self.doctor.name}"

