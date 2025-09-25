from django import forms
from .models import Document
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from django import forms
from .models import Document

DOCUMENT_TYPE_CHOICES = [
    ('policy', 'Policy Document'),
    ('memo', 'Memo'),
    ('proposal', 'Proposal'),
    ('Others', 'Others'),
]

class DocumentForm(forms.ModelForm):
    document_type = forms.ChoiceField(choices=DOCUMENT_TYPE_CHOICES, required=True)
    title = forms.CharField(max_length=100, required=True)
    prompt = forms.CharField(widget=forms.Textarea, required=True)
    recipient = forms.CharField(max_length=100, required=True, label="To")  # Add recipient field

    class Meta:
        model = Document
        fields = ['document_type', 'title', 'prompt', 'recipient']


# This is about users profile
from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'contact', 'address', 'bio', 'company']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control'}),
            'company': forms.TextInput(attrs={'class': 'form-control'}),
        }

    
# This form is for users registrations
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Email'}))
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Username'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user



