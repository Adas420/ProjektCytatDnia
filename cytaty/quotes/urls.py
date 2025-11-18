from django.urls import path

from . import views

app_name = 'quotes'

urlpatterns = [
    path('dodaj/', views.add_quote, name='add'),
    path('', views.random_quote, name='random'),
]
