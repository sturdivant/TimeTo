from django import forms
from django.contrib.auth.forms import UserCreationForm

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Your Email Address")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = "Choose a Username"
        self.fields['password2'].label = "Confirm Password"
        self.fields['password1'].help_text = ""
        self.fields['password2'].help_text = ""
        self.fields['username'].help_text = ""

# class RSVP(rsvp):
#   name = forms.CharField(max_length= 30, label= "Username")
#   email = forms.EmailField(required= True, label= "Enter a valid Email Address")


    # def something():
    # add things here but wait until I figure them out first
    # dont uncomment out code in case it dont work