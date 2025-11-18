from django.contrib import admin
from django.urls import path, include
from app.views import *
from django.views.generic.base import TemplateView
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('', TemplateView.as_view(template_name="home.html"), name="home")
]