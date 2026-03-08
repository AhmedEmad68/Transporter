from django.db import models
from trips.models import Trip, AddOn
# Create your models here.
class Booking(models.Model):
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
    )

    trip = models.ForeignKey(
        Trip,
        on_delete=models.CASCADE
    )

    addons = models.ManyToManyField(AddOn, blank=True)
    customer_name = models.CharField(max_length=255)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=50)
    travel_date = models.DateField()
    total_price = models.DecimalField(decimal_places=2, max_digits=10)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.trip.title}"