from django import forms
from .models import Blog

class postForm(forms.ModelForm):
     class Meta :
      model = Blog
      fields = ["title", "content"]