from django import forms
from .models import ChaiVarity

class ChaiVarityFrom(forms.Form):
    chai_varity = forms.ModelChoiceField(queryset=ChaiVarity.objects.all(),label="Select cahi varity")