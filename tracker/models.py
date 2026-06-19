import random
import string
from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('customer', 'Customer'),
        ('admin', 'Admin'),
    )
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')

    # Ensure email is unique
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.name} ({self.role})"


class Parcel(models.Model):
    STATUS_CHOICES = (
        ('Booked', 'Booked'),
        ('Dispatched', 'Dispatched'),
        ('In Transit', 'In Transit'),
        ('Delivered', 'Delivered'),
    )

    COURIER_TYPES = (
        ('Standard', 'Standard Delivery'),
        ('Express', 'Express Delivery'),
        ('Overnight', 'Overnight Delivery'),
    )

    tracking_id = models.CharField(max_length=50, unique=True, editable=False)
    sender_name = models.CharField(max_length=255)
    sender_address = models.TextField()
    receiver_name = models.CharField(max_length=255)
    receiver_address = models.TextField()
    weight = models.DecimalField(max_digits=10, decimal_places=2)
    courier_type = models.CharField(max_length=50, choices=COURIER_TYPES, default='Standard')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Booked')
    booking_date = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='parcels')

    def save(self, *args, **kwargs):
        # Generate a unique tracking ID if it doesn't exist
        if not self.tracking_id:
            while True:
                new_id = 'TRK' + ''.join(random.choices(string.digits, k=9))
                if not Parcel.objects.filter(tracking_id=new_id).exists():
                    self.tracking_id = new_id
                    break
        
        is_new = self.pk is None
        old_status = None
        if not is_new:
            old_status = Parcel.objects.get(pk=self.pk).status

        super().save(*args, **kwargs)

        # Create initial tracking history if it's new
        if is_new:
            TrackingHistory.objects.create(
                parcel=self,
                status=self.status,
                location='Origin Sorting Facility',
            )
        # If status changed but wasn't handled in view, log it
        elif old_status != self.status:
            # Avoid duplicate logs if already logged in views.py
            latest_history = self.history.order_by('-updated_at').first()
            if not latest_history or latest_history.status != self.status:
                TrackingHistory.objects.create(
                    parcel=self,
                    status=self.status,
                    location=f'Updated to {self.status}',
                )

    def __str__(self):
        return f"{self.tracking_id} - {self.status}"


class TrackingHistory(models.Model):
    parcel = models.ForeignKey(Parcel, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=20, choices=Parcel.STATUS_CHOICES)
    location = models.CharField(max_length=255)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.parcel.tracking_id} - {self.status} at {self.location}"
