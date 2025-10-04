from django.forms import ModelForm
from .models import User,Note
from django.contrib.auth.forms import UserCreationForm

class Userform(ModelForm):
    class Meta:
        model=User
        fields=['name', 'email' ,'password']

class CustomUserCreationForm(UserCreationForm): #to create a new user
    class Meta:
        model = User  # ✅ Use your custom user model the user added to this model
        fields = ['username', 'email', 'password1', 'password2']


class Noteform(ModelForm):
    class Meta:
        model= Note
        fields='__all__'
        exclude=['user']


