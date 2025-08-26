from rest_framework.routers import DefaultRouter
from .views import RideViewSet,RideEventViewSet
from django.urls import path, include

router = DefaultRouter()
router.register(r'rides', RideViewSet, basename='rides')
#router.register(r'ride-events', RideEventViewSet, basename='ride-events') # Uncomment to expose RideEvent endpoints

urlpatterns = [
    path('', include(router.urls)),
]
