from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import JobPosting, UserApplication, Feedback


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'}))
    first_name = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={'placeholder': 'First name'}))
    last_name = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={'placeholder': 'Last name'}))

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data.get('first_name', '')
        user.last_name = self.cleaned_data.get('last_name', '')
        if commit:
            user.save()
        return user


class JobPostingForm(forms.ModelForm):
    class Meta:
        model = JobPosting
        fields = ['title', 'company', 'type', 'description', 'location', 'requirements', 'deadline', 'is_active']
        widgets = {
            'deadline': forms.DateInput(format='%Y-%m-%d', attrs={'class': 'datepicker', 'placeholder': 'Select deadline', 'readonly': 'readonly'}),
            'description': forms.Textarea(attrs={'rows': 5}),
            'requirements': forms.Textarea(attrs={'rows': 4}),
        }


class UserApplicationForm(forms.ModelForm):
    resume = forms.FileField(
        required=True,
        error_messages={
            'required': 'Without resume uploaded job cant be applied'
        },
        widget=forms.ClearableFileInput(attrs={'accept': '.pdf,.doc,.docx'})
    )

    class Meta:
        model = UserApplication
        fields = ['resume']


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['subject', 'message', 'rating']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Share your thoughts...'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Subject (optional)'}),
        }


class InterviewScheduleForm(forms.ModelForm):
    interview_date = forms.DateTimeField(
        input_formats=[
            '%Y-%m-%dT%H:%M',    # HTML5 datetime-local
            '%Y-%m-%d %H:%M:%S', # common django format
            '%Y-%m-%d %H:%M',    # format without seconds
            '%d/%m/%Y %H:%M',    # local format
        ],
        widget=forms.DateTimeInput(
            format='%Y-%m-%d %H:%M',
            attrs={'class': 'datetimepicker', 'placeholder': 'Select date & time (optional)', 'readonly': 'readonly'}
        ),
        required=False
    )

    class Meta:
        model = UserApplication
        fields = ['interview_date', 'status', 'notes']
        widgets = {
            'notes': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'Interview instructions, location, link…'
                }
            ),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class StatusUpdateForm(forms.ModelForm):
    class Meta:
        model = UserApplication
        fields = ['status']