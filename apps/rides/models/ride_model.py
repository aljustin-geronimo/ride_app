from django.db import models
from apps.users.models import User

class Ride(models.Model):
    STATUS_BOOKED = 'booked'
    STATUS_EN_ROUTE = 'en-route'
    STATUS_PICKUP = 'pickup'
    STATUS_DROPOFF = 'dropoff'
    STATUS_CHOICES = [
        (STATUS_BOOKED, 'Booked'),
        (STATUS_EN_ROUTE, 'En Route'),
        (STATUS_PICKUP, 'Pickup'),
        (STATUS_DROPOFF, 'Dropoff'),
    ]

    id_ride = models.AutoField(primary_key=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_BOOKED
    )
    
    
    id_rider = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rides_as_rider')
    id_driver = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='rides_as_driver')
    
    
    pickup_latitude = models.FloatField()
    pickup_longitude = models.FloatField()
    dropoff_latitude = models.FloatField()
    dropoff_longitude = models.FloatField()
    
   
    pickup_time = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "rides"

    def __str__(self):
        return f"Ride {self.id_ride} ({self.status})"