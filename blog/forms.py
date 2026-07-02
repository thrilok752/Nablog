from django import forms
from .models import comments
class commentform(forms.ModelForm):
    class Meta:
        model=comments
        fields=["commenter_name","comment"]
        labels={
            "commenter_name":"Your Name",
            "comment":"Your Comment"
        }