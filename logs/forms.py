from django import forms
from .models import DeliveryLog

class DeliveryLogForm(forms.ModelForm):
    class Meta:
        model = DeliveryLog
        fields = ['restaurant_name', 'fee', 'distance']