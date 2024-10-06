from django import forms
from agriApp import models
from agriApp.models import Vegetables


class save_vegetable(forms.Form):

        name = forms.CharField(label="Crop name", max_length=100)
        acre = forms.FloatField(label="acre")
        cultivated_date = forms.CharField(label="date")
        harvest_date = forms.CharField(label="hdate")
        post_date = forms.CharField(label="pdate")

# Create custom widget in your forms.py file.
class DateInput(forms.DateInput):
    input_type = 'date'


# Form class in forms.py
class CalendarForm(forms.Form):
    """
    Last Active Date Form
    """
    cdate = forms.DateField(widget=DateInput)


