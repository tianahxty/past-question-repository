
from django import forms
from .models import PastQuestion, Rating


class PastQuestionForm(forms.ModelForm):
    class Meta:
        model = PastQuestion
        fields = [
            'university',
            'course_code',
            'course_title',
            'level',
            'semester',
            'exam_year',
            'file',
        ]

        widgets = {
            'university': forms.Select(attrs={'class': 'form-select'}),
            'course_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. CHM 101'
            }),
            'course_title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. General Chemistry'
            }),
            'level': forms.Select(attrs={'class': 'form-select'}),
            'semester': forms.Select(attrs={'class': 'form-select'}),
            'exam_year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 2024'
            }),
            'file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.jpg,.jpeg,.png'
            }),
        }
    
    
    def clean_file(self):
        uploaded_file = self.cleaned_data.get('file')

        if uploaded_file:
            allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']
            extension = uploaded_file.name.lower().rsplit('.', 1)

            if len(extension) < 2:
                raise forms.ValidationError(
                    'Please upload a PDF or image file.'
                )

            file_extension = '.' + extension[-1]

            if file_extension not in allowed_extensions:
                raise forms.ValidationError(
                    'Only PDF, JPG, JPEG, and PNG files are allowed.'
                )

            if uploaded_file.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    'The file must not exceed 5 MB.'
                )

        return uploaded_file
    
class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['score', 'comment']

        widgets = {
            'score': forms.Select(
                choices=[
                    (1, '1 - Poor'),
                    (2, '2 - Fair'),
                    (3, '3 - Good'),
                    (4, '4 - Very Good'),
                    (5, '5 - Excellent'),
                ],
                attrs={'class': 'form-select'}
            ),
            'comment': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Share your experience with this past question...',
                    'rows': 3,
                }
            ),
        }
