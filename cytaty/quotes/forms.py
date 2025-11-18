from django import forms

from .models import Quote


class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ['author', 'content']
        widgets = {
            'author': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Autor'}),
            'content': forms.Textarea(
                attrs={'class': 'form-control', 'placeholder': 'Tresc cytatu', 'rows': 4}
            ),
        }
        labels = {
            'author': 'Autor',
            'content': 'Tresc',
        }

    def clean_author(self):
        author = self.cleaned_data['author'].strip()
        if not author:
            raise forms.ValidationError('Podaj autora cytatu.')
        return author

    def clean_content(self):
        content = self.cleaned_data['content'].strip()
        if not content:
            raise forms.ValidationError('Podaj tresc cytatu.')
        return content
