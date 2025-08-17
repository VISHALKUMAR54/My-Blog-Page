from django import forms
from .models import Comments

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comments
        exclude = ["post"]
        lables = {
            "user_name" : "Your Name",
            "user_email" : "Your E-mail",
            "text" : "Your Comment"
        }