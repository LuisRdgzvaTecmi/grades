from django import forms
from .models import Subject, GradableActivity


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject name',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Optional description',
                'rows': 3,
            }),
        }


class GradableActivityForm(forms.ModelForm):
    class Meta:
        model = GradableActivity
        fields = ['activity_type', 'grade', 'date', 'notes']
        widgets = {
            'activity_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'grade': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0 – 100',
                'min': '0',
                'max': '100',
                'step': '0.01',
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Optional notes',
                'rows': 3,
            }),
        }
