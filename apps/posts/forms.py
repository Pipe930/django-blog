from django.forms import ModelForm
from .models import Post, Comment, Category, Tag
from django_ckeditor_5.widgets import CKEditor5Widget

class CreatePostForm(ModelForm):

    class Meta:
        model = Post
        fields = ('title', 'subtitle', 'content', 'thumbnail', 'published', 'category', 'author')
        widgets = {
            "content": CKEditor5Widget(
                attrs={"class": "django_ckeditor_5"}, config_name="default"
            )
        }

class CreateCommentForm(ModelForm):

    class Meta:
        model = Comment
        fields = ('content',)

class CreateCategoryForm(ModelForm):

    class Meta:
        model = Category
        fields = ('name', 'description')

class CreateTagForm(ModelForm):

    class Meta:
        model = Tag
        fields = ('name',)