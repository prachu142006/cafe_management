from django import forms
from .models import CafeItem


class CafeItemForm(forms.ModelForm):

    class Meta:

        model = CafeItem

        fields = [
            'item_name',
            'price',
            'category'
        ]

        widgets = {

            'item_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter item name'
            }),

            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price',
                'step': '0.01'
            }),

            'category': forms.Select(attrs={
                'class': 'form-select'
            }),

        }