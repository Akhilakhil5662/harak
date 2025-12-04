from django import forms
from .models import Sign


class Signform(forms.ModelForm):
    class Meta:
        model=Sign
        fields="__all__"

    def clean_email(self):
        email=self.cleaned_data.get("email")
        if Sign.objects.filter(email=email):
            raise forms.ValidationError("email already taken")
        return email