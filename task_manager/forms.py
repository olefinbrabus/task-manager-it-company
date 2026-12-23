from django import forms

from task_manager.models import Position


class PositionForm(forms.ModelForm):
    class Meta:
        model = Position
        fields = ("name",)
        labels = {"name": "Position name"}
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control-lg",
                    "placeholder": "e.g. Python Developer",
                }
            ),
        }
