from django import forms

class NewsForm(forms.Form):
    query = forms.CharField(label='Тема', max_length=100, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите тему для поиска новостей'
    }))