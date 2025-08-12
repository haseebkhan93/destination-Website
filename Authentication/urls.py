from django.urls import path
from . import views

urlpatterns = [
    path('user/', views.combined_auth_view, name='auth_combined'),
    path('logout/',views.logout_user, name='logout_user'),
    
]