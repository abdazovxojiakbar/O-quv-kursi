from django.urls import path

from account import views

urlpatterns = [
    path('', views.create_registration, name='create_registration'),
]