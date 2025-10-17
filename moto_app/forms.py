from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import SellVehicle, Profile
from captcha.fields import CaptchaField


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        exclude = ['user']

class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)
    captcha = CaptchaField() 

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email']

class SellVehicleForm(forms.ModelForm):
    image1 = forms.ImageField(required=False)
    image2 = forms.ImageField(required=False)
    image3 = forms.ImageField(required=False)
    image4 = forms.ImageField(required=False)

    class Meta:
        model = SellVehicle
        fields = ['title', 'brand', 'vehicle_type' ,'model', 'year', 'price', 'km_driven', 'description']