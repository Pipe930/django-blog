from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.utils.text import slugify
from .models import Category, Tag

@receiver(pre_save, sender=Category, dispatch_uid="category_slug")
@receiver(pre_save, sender=Tag, dispatch_uid="tag_slug")
def set_slug(sender, instance, **kwargs):
    if not instance.pk:
        instance.slug = slugify(instance.name)
        return

    old = sender.objects.filter(pk=instance.pk).only("name", "slug").first()
    if not old:
        return

    if old.name != instance.name:
        instance.slug = slugify(instance.name)