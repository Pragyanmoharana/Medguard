from django.urls import path
from .views import (
    medicine_list,
    medicine_detail,
    expiry_status,
    dashboard_stats,
    signup
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('', medicine_list, name='medicine_list'),
    path('<int:pk>/', medicine_detail, name='medicine_detail'),
    path('expiry-status/', expiry_status, name='expiry_status'),
    path('dashboard/', dashboard_stats, name='dashboard_stats'),

    path('signup/', signup, name='signup'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]