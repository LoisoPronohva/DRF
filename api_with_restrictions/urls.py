from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.response import Response
from rest_framework.decorators import api_view
from advertisements.views import AdvertisementViewSet

router = DefaultRouter()
router.register('advertisements', AdvertisementViewSet, basename='advertisement')


@api_view(['GET'])
def api_root(request):
    return Response({
        "message": "Добро пожаловать в API объявлений 👋",
        "endpoints": {
            "admin": "/admin/",
            "advertisements": "/api/advertisements/",
        }
    })


urlpatterns = [
    path('', api_root),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
