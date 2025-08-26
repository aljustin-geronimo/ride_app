from rest_framework import viewsets
from apps.rides.models import Ride, RideEvent
from apps.rides.serializers import RideSerializer
from apps.rides.pagination import RidePagination
from apps.rides.filters import RideFilter
from permissions import DynamicRoleBasePermission
from rest_framework.permissions import IsAuthenticated

from django.utils import timezone
from datetime import timedelta
from django.db.models import Prefetch
from apps.rides.utils import sort_rides
from rest_framework.response import Response



class RideViewSet(viewsets.ModelViewSet):
    serializer_class = RideSerializer
    pagination_class = RidePagination
    filterset_class = RideFilter
    permission_classes = [IsAuthenticated, DynamicRoleBasePermission]

    action_roles = {
        'create': ['rider'],          
        'update': ['driver'],         
        'partial_update': ['driver'],
        'retrieve': ['rider', 'driver', 'admin'],
        'list': ['driver', 'admin','rider'],
        'destroy': ['admin'],        
    }

    def get_permissions(self):
        for perm in self.permission_classes:
            if issubclass(perm, DynamicRoleBasePermission):
                perm.role_map = self.action_roles
        return super().get_permissions()

    def get_queryset(self):
        last_24h = timezone.now() - timedelta(hours=24)

        queryset = Ride.objects.all().select_related('id_rider', 'id_driver').prefetch_related(
            Prefetch('ride_events', queryset=RideEvent.objects.filter(created_at__gte=last_24h))
        )
        
        sort_by = self.request.query_params.get('sort_by')
        sort_order = self.request.query_params.get('sort_order', 'asc')
        lat = self.request.query_params.get('lat')
        lng = self.request.query_params.get('lng')
        queryset = sort_rides(queryset, sort_by, sort_order, lat, lng)

        return queryset

    def update(self, request, *args, **kwargs):
        ride = self.get_object()
        previous_status = ride.status

        data = request.data.copy()

        if request.user.role == 'driver':
            data['id_driver'] = request.user.pk
       
        serializer = self.get_serializer(ride, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        if 'status' in serializer.validated_data and serializer.validated_data['status'] != previous_status:
            RideEvent.objects.create(
                id_ride=ride,
                description=serializer.validated_data['status']
            )

        ride.refresh_from_db()
        serializer = self.get_serializer(ride)    

        return Response(serializer.data, status=200)



# Used for multiple ride creation. Used for seeding multiple Rides
'''
    def create(self, request, *args, **kwargs):
        if isinstance(request.data, list):
            serializer = self.get_serializer(data=request.data, many=True)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return super().create(request, *args, **kwargs)
'''