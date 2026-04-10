from django.db import models
from django.contrib.auth.models import User
from destinations.models import Destination

class Itinerary(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='my_itineraries')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    duration_days = models.IntegerField(default=1)
    
    def __str__(self):
        return f"{self.title} by {self.user.username}"

class ItineraryDestination(models.Model):
    itinerary = models.ForeignKey(Itinerary, related_name='destinations', on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    day_number = models.IntegerField()

    class Meta:
        ordering = ['day_number']
