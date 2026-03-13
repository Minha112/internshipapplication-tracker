from django import forms
from .models import Application

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['resume']
