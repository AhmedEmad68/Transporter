from django.db import models

# Create your models here.
class Company(models.Model):
    name = models.CharField(max_length = 255)
    email = models.EmailField()
    phone = models.CharField(max_length = 50)
    website = models.URLField(blank= True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
