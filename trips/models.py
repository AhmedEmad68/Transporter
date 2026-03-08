from django.db import models
from companies.models import Company
# Create your models here.
class Trip(models.Model):
    Company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="trips"
    )

    title = models.CharField(max_length=100)
    description = models.TextField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=100, help_text='example: 4 hours')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class AddOn(models.Model):
    trip = models.ForeignKey(
        Trip,
        on_delete=models.CASCADE,
        related_name="addons"
    )

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} - {self.trip.title}"