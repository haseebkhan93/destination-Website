from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('destination/', views.destination, name='destination'),
    path('destination/<slug>', views.detail, name='destination_detail'),
    path('country_form/', views.country_form, name='country_form'),
    path('contact/', views.contact, name='contact'),
]
