from django import forms
from .models import CustomUser

class CustomerRegistrationForm(forms.ModelForm):
    is_teacher = forms.BooleanField(required=False, initial=False)
    class Meta:
        model = CustomUser
        fields = [
            'username',
            'email',
            'password',
            'is_teacher',
        ]
