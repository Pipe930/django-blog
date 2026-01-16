from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.utils.text import slugify
from .models import Post
from uuid import uuid4

def define_slug(instance):
    uuid_str = str(uuid4())[:8]
    return slugify(f"{instance.title}-{uuid_str}")

@receiver(pre_save, sender=Post, dispatch_uid="category_slug")
def set_slug(sender, instance, **kwargs):
    if not instance.pk:
        instance.slug = define_slug(instance)
        return

    old = sender.objects.filter(pk=instance.pk).only("name", "slug").first()
    if not old:
        return

    if old.name != instance.name:
        instance.slug = define_slug(instance)