from django import forms
from .models import Paper

class PaperUploadForm(forms.ModelForm):
    class Meta:
        model = Paper
        fields = ['title', 'category', 'exam', 'subject', 'year', 'language', 'description', 'pdf_file', 'answer_key_pdf', 'thumbnail', 'tags', 'difficulty']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
