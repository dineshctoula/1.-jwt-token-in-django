from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # JWT
    path('token/', TokenObtainPairView.as_view(), name='token'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Register
    path('register/', views.register, name='register'),


    path('login/', views.login, name='login'),



     path('public-dashboard/', views.public_dashboard, name='public_dashboard'),



      path('private-dashboard/', views.private_dashboard, name='private_dashboard'),



      path('dashboard/', views.dashboard),
]


