from django.urls import path
from . import views

app_name = 'spiral'

urlpatterns = [
    path('', views.home, name='home'),
]