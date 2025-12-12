from django.forms import ModelForm
from .models import Category, Tag

class CreateCategoryForm(ModelForm):

    class Meta:
        model = Category
        fields = ('name', 'description')

class CreateTagForm(ModelForm):

    class Meta:
        model = Tag
        fields = ('name',)