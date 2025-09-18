from django.contrib import admin
from django.urls import path, include
from . import views
from rest_framework.authtoken.views import obtain_auth_token


from rest_framework.routers import DefaultRouter


router = DefaultRouter()

router.register(r'contacts', views.ContactViewSet)

urlpatterns = [
    path('api/', include(router.urls)),

    path('api/token/', obtain_auth_token),  # Provides /api/token/ POST for auth
]
