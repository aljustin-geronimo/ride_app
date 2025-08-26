from django.db import models
from apps.rides.models import Ride


class RideEvent(models.Model):
    id_ride_event = models.AutoField(primary_key=True)
    id_ride = models.ForeignKey(Ride, on_delete=models.CASCADE, related_name='ride_events')
    description = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ride_events"

    def __str__(self):
        return f"RideEvent {self.id_ride_event} for Ride {self.id_ride.id_ride}"