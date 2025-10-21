from django import forms
from django.core.exceptions import ValidationError
from .models import Category, Post 
from .models import Response  

class SearchForm(forms.Form):
    query = forms.CharField(
        max_length=100,
        required=False,
        label='Поиск',
        widget=forms.TextInput(attrs={
            'class': 'form-control me-1 flex-grow-2',
            'placeholder': 'Введите ключевые слова или #категория...'
        })
    )

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'text', 'category', 'image', 'video']  
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите заголовок'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Введите текст поста', 'rows': 5}),
            'category': forms.SelectMultiple(attrs={'class': 'form-control'}), 
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'video': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Заголовок',
            'text': 'Текст',
            'category': 'Категории',
            'image': 'Изображение (опционально)',
            'video': 'Видео (опционально)',
        }

class ResponseForm(forms.ModelForm):
    class Meta:
        model = Response
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control', 
                'placeholder': 'Напиши свой отклик...', 
                'rows': 3
            }),
        }
        labels = {
            'text': 'Текст отклика',
        }
    
    def clean_text(self):
        text = self.cleaned_data.get('text')
        if not text or len(text.strip()) < 1:
            raise ValidationError('Отклик не может быть пустым.')
        return text.strip() 
