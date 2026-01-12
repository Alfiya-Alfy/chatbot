from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('get-response/', views.get_response, name='get_response'),
]
