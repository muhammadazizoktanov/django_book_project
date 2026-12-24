from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'published_year', 'description', 'is_read']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'input-field', 'placeholder': 'Masalan: O‘tkan kunlar'}),
            'author': forms.TextInput(attrs={'class': 'input-field', 'placeholder': 'Abdulla Qodiriy'}),
            'published_year': forms.NumberInput(attrs={'class': 'input-field', 'placeholder': '1926'}),
            'description': forms.Textarea(attrs={'class': 'input-field', 'rows': 4, 'placeholder': 'Kitob haqida qisqacha...'}),
            'is_read': forms.CheckboxInput(attrs={'class': 'checkbox-field'}),
        }