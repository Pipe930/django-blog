from django.db import models
from django.utils.text import slugify

# Create your models here.
class Category(models.Model):

    id_category = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'category'
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):

        old = self.__class__.objects.filter(pk=self.pk).first()
        
        if not self.slug or old.name != self.name:
            self.slug = slugify(self.name)
        return super().save(*args, **kwargs)
    
class Tag(models.Model):

    id_tag = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        db_table = 'tag'
        verbose_name = 'Tag'
        verbose_name_plural = 'Tags'
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):

        old = self.__class__.objects.filter(pk=self.pk).first()

        if not self.slug or old.name != self.name:
            self.slug = slugify(self.name)
        return super().save(*args, **kwargs)