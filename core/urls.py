from django.urls import path
from . import views

urlpatterns = [
    path('',           views.home,        name='home'),
    path('about/',     views.about,       name='about'),
    path('what-we-do/', views.what_we_do, name='what_we_do'),
    path('contact/',   views.contact,     name='contact'),
]
