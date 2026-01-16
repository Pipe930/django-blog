from apps.common.models import BaseModel, SoftDeleteModel
from django.contrib.auth import get_user_model
from django_ckeditor_5.fields import CKEditor5Field
from apps.taxonomy.models import Category, Tag
from django.db import models
from os.path import join
from datetime import datetime

User = get_user_model()

def name_image(request, name_image):
    name_old = name_image
    date_now = datetime.now().strftime('%Y%m%d%H:%M:%S')
    name_image = '%s%s' % (date_now, name_old)
    return join('posts/thumbnails/', name_image)

class Post(BaseModel, SoftDeleteModel):

    id_post = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    slug = models.SlugField(unique=True)
    content = CKEditor5Field('Text', config_name='default', null=True, blank=True)
    thumbnail = models.ImageField(upload_to=name_image, blank=True, null=True)
    published = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)
    comments_count = models.PositiveIntegerField(default=0)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, blank=True, null=True, related_name="posts")
    tags = models.ManyToManyField(Tag, blank=True, related_name="posts")

    class Meta:
        db_table = 'post'
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
    
    def __str__(self):
        return self.title

    def sum_views_count(self):
        self.views_count += 1
        self.save(update_fields=["views_count"])
    
    def sum_likes(self):
        self.likes += 1
        self.save(update_fields=["likes"])
    
    def rest_likes(self):
        if self.likes > 0:
            self.likes -= 1
            self.save(update_fields=["likes"])
    
    def sum_dislikes(self):
        self.dislikes += 1
        self.save(update_fields=["dislikes"])
    
    def rest_dislikes(self):
        if self.dislikes > 0:
            self.dislikes -= 1
            self.save(update_fields=["dislikes"])
    
    def sum_comments_count(self):
        self.comments_count += 1
        self.save(update_fields=["comments_count"])

class Reaction(models.Model):

    id_reaction = models.BigAutoField(primary_key=True)
    reaction = models.BooleanField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="reactions")

    class Meta:
        db_table = 'reaction'
        verbose_name = 'Reaction'
        verbose_name_plural = 'Reactions'
        unique_together = ('user', 'post')

class Comment(BaseModel, SoftDeleteModel):

    id_comment = models.BigAutoField(primary_key=True)
    content = models.TextField()
    likes = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")

    class Meta:
        db_table = 'comment'
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'


class PostViews(models.Model):

    id_post_views = models.BigAutoField(primary_key=True)
    create_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="views")

    class Meta:
        db_table = 'post_views'
        verbose_name = 'PostViews'
        verbose_name_plural = 'PostViews'
        unique_together = ('user', 'post')