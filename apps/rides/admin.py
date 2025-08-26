from django.contrib import admin
from .models import Ride,RideEvent

@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = ('id_ride', 'status', 'id_rider', 'id_driver', 'pickup_time')
    list_filter = ('status',)
    search_fields = ('id_rider__username', 'id_driver__username')
    ordering = ('pickup_time',)

@admin.register(RideEvent)
class RideEventAdmin(admin.ModelAdmin):
    list_display = ('id_ride_event', 'id_ride', 'description', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('description', 'id_ride__id_ride')
    ordering = ('-created_at',)