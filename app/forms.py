from django import forms

LANG_CHOICES = [
    ('en', 'English'),
    ('ml', 'Malayalam'),
    ('ar', 'Arabic'),
    ('hi', 'Hindi'),
    ('ta', 'Tamil'),
]

class TranslationForm(forms.Form):
   text = forms.CharField(label='Text to Translate', 
                          widget=forms.Textarea(attrs={'rows':4}))
   src_lang = forms.ChoiceField(label='Source Language', 
                                choices=LANG_CHOICES)
   dest_lang = forms.ChoiceField(label='To', 
                                 choices=LANG_CHOICES)
