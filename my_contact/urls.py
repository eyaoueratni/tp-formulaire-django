from django.contrib import admin
from django.urls import path,include

from my_contact import views

urlpatterns = [
        path('controle', views.controleform1 ,name='controle'),
        path('contact2/', views.controleform2, name='contact2'),
        path('contact3/', views.controleform2, name='contact3'),
         path('contact/', views.contactView, name='contact'),  # URL for the contact form
         path('success/', views.successView, name='success'),  # URL for success page
]