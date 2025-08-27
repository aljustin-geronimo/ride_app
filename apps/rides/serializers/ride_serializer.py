from rest_framework import serializers
from apps.rides.models import Ride
from apps.users.serializers import UserSerializer
from apps.users.models import User
from django.utils import timezone
from datetime import timedelta
from .ride_event_serializer import RideEventSerializer

class RideSerializer(serializers.ModelSerializer):
    
    rider = UserSerializer(source='id_rider', read_only=True)
    driver = UserSerializer(source='id_driver', read_only=True)

    id_driver = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True, allow_null=True)

    todays_ride_events = serializers.SerializerMethodField()
    
    def get_todays_ride_events(self, obj):
        return RideEventSerializer(obj.ride_events.all(), many=True).data
    
    def create(self, validated_data):
        user = self.context['request'].user
        validated_data['id_rider'] = user
        return super().create(validated_data)
    
    class Meta:
        model = Ride
        fields = [
            'id_ride', 'status',
            'rider', 'driver',
            'pickup_latitude', 'pickup_longitude',
            'dropoff_latitude', 'dropoff_longitude',
            'pickup_time',
            'todays_ride_events',
            'id_driver'
        ]