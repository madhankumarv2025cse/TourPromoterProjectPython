from django.db import models
from django.contrib.auth.models import User
from destinations.models import Destination

class Guide(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='guide_profile')
    bio = models.TextField()
    contact_email = models.EmailField()
    destinations_covered = models.ManyToManyField(Destination)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)

    def __name__(self):
        return self.user.get_full_name() or self.user.username

    def __str__(self):
        return self.user.username

class Booking(models.Model):
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE, related_name='bookings')
    tourist = models.ForeignKey(User, on_delete=models.CASCADE, related_name='my_bookings')
    tourist_name = models.CharField(max_length=200)
    tourist_email = models.EmailField()
    booking_date = models.DateField()
    status = models.CharField(max_length=20, choices=[
        ('PENDING', 'Pending'), ('CONFIRMED', 'Confirmed'), ('CANCELLED', 'Cancelled')
    ], default='PENDING')

    def __str__(self):
        return f"{self.tourist_name} - {self.guide.name} ({self.booking_date})"
