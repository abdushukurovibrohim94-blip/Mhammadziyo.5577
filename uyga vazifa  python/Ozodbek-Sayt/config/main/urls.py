from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('create/', Students_create, name='create'),
]