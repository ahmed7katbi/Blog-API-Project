
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
path('api/token/', TokenObtainPairView.as_view()),
path('', include('posts.urls')),
]
