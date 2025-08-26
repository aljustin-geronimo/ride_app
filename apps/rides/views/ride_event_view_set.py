from rest_framework import viewsets
from apps.rides.models import RideEvent
from apps.rides.serializers import RideEventSerializer

class RideEventViewSet(viewsets.ModelViewSet):
    queryset = RideEvent.objects.all()
    serializer_class = RideEventSerializer