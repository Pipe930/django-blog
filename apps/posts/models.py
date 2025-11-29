from apps.common.models import BaseModel, SoftDeleteModel
from django.contrib.auth import get_user_model
from django.db import models
from uuid import uuid4
from django.utils.text import slugify

User = get_user_model()

class Post(BaseModel, SoftDeleteModel):

    id_post = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    slug = models.SlugField(max_length=255, unique=True)
    content = models.TextField()
    thumbnail = models.ImageField(upload_to='posts/thumbnails/', blank=True, null=True)
    published = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)
    comments_count = models.PositiveIntegerField(default=0)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')

    class Meta:
        db_table = 'post'
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            uuid_str = str(uuid4())[:16]
            self.slug = slugify(f"{self.title}-{uuid_str}")
        super().save(*args, **kwargs)