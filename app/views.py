from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView

# Create your views here.
class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

def event_list(request):
    qs = Event.objects.filter(is_public=True).order_by("starts_at")
    tag = request.GET.get("tag")
    if tag:
        qs = qs.filter(tag__iscontains=tag)
    return render(request, "events/event_list.html", {"events": qs, "tag": tag})

# def event_detail(request, pk:int):

    # 