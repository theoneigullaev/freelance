from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('username', 'email', 'role')

AVAILABLE_SKILLS = [
    ('Python', 'Python'),
    ('Django', 'Django'),
    ('React', 'React'),
    ('Figma', 'Figma'),
    ('UI/UX', 'UI/UX'),
    ('Web Design', 'Web Design'),
    ('DevOps', 'DevOps'),
    ('PostgreSQL', 'PostgreSQL'),
    ('Copywriting', 'Копирайтинг'),
    ('SMM', 'SMM / Маркетинг'),
]

class ProfileUpdateForm(forms.ModelForm):
    skills_list = forms.MultipleChoiceField(
        choices=AVAILABLE_SKILLS, 
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Навыки (выберите из списка)"
    )

    class Meta:
        model = CustomUser
        fields = ('first_name', 'last_name', 'bio', 'hourly_rate', 'portfolio_url', 'avatar')
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Расскажите о себе, вашем опыте и достижениях...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.skills:
            # Разбиваем строку навыков обратно в список для чекбоксов
            self.initial['skills_list'] = [s.strip() for s in self.instance.skills.split(',')]

    def save(self, commit=True):
        user = super().save(commit=False)
        selected_skills = self.cleaned_data.get('skills_list', [])
        user.skills = ', '.join(selected_skills)
        if commit:
            user.save()
        return user
