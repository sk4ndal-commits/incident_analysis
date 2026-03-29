from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AssetViewSet, IncidentViewSet

router = DefaultRouter()
router.register(r'assets', AssetViewSet)
router.register(r'incidents', IncidentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
