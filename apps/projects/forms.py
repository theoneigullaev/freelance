from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'category', 'description', 'budget', 'deadline', 'status']
    
    deadline = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}), 
        required=False,
        label="Дедлайн"
    )
