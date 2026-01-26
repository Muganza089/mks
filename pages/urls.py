from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('a-propos/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('computer/', views.computerScience, name='computer'),
    path('welding_construction/', views.welding_construction, name='welding_construction'),
    path('cctv/', views.cctv, name='cctv'),
    
    
    
]

