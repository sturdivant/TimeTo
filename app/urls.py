from django.contrib import admin
from django.urls import path, include
from app.views import *
from django.views.generic.base import TemplateView
from .views import SignUpView

urlpatterns = [
    path('signup/', SignUpView.as_view(), name="signup"),
    path('', TemplateView.as_view(template_name="home.html"), name="home")
]