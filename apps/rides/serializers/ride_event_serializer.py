from rest_framework import serializers
from apps.rides.models import Ride, RideEvent   

class RideEventSerializer(serializers.ModelSerializer):
    id_ride = serializers.PrimaryKeyRelatedField(queryset=Ride.objects.all(), write_only=True)

    class Meta:
        model = RideEvent
        fields = ['id_ride_event', 'id_ride', 'description', 'created_at']
        read_only_fields = ['id_ride_event', 'created_at']