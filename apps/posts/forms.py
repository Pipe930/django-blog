from django.forms import ModelForm
from .models import Post

class CreatePostForm(ModelForm):

    class Meta:
        model = Post
        fields = ['title', 'subtitle', 'content', 'thumbnail', 'published', 'category', 'author']