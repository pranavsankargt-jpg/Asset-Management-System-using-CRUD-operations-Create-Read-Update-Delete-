from django import forms
from .models import Details

class AssetForm(forms.ModelForm):
    class Meta:
        model = Details
        fields = '__all__'

        widgets = {
            field.name: forms.TextInput(attrs={'class': 'form-control'})
            for field in Details._meta.fields
        }
