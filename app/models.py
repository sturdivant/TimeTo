from django.db import models

# Create your models here.
class Log_In(models.Model):
    username = models.TextField(max_length=30)
    password = models.TextField(max_length=20)
    email = models.TextField(max_length=50)

class User(models.Model):
    user= models.ForeignKey(Log_In, on_delete=models.CASCADE)

class Event(models.Model):
    title = models.CharField(max_length=200)
    starts_at = models.DateTimeField()
    location = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)

class RSVP(models.Model):
    event = models.ForeignKey(Event, related_name='rsvps', on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
