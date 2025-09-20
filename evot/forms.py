from django import forms
from .models import StudentRequest, Candidate

class StudentRequestForm(forms.ModelForm):
    class Meta:
        model = StudentRequest
        fields = ['first_name', 'last_name', 'email', 'branch', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

class CandidateForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['name', 'email', 'student_id', 'branch', 'year', 'phone', 'manifesto', 'photo']
        widgets = {
            'manifesto': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
        }

class VoteForm(forms.Form):
    candidate_index = forms.IntegerField(widget=forms.HiddenInput)

class FeedbackForm(forms.Form):
    feedback_text = forms.CharField(widget=forms.Textarea(attrs={'rows':4, 'cols':40}))
