from django.db import Error, models
from .managers import SoftDeleteManager
from django.utils import timezone

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class SoftDeleteModel(models.Model):
    is_deleted = models.BooleanField(default=False)
    delete_at = models.DateTimeField(null=True, blank=True)
    objects = SoftDeleteManager()
    all_objects = models.Manager()

    def soft_delete(self):
        self.is_deleted = True
        self.delete_at = timezone.now()
        self.save()

    def restore(self):
        self.is_deleted = False
        self.delete_at = None
        self.save()

    def delete(self):
        raise Error("Use the soft_delete method instead of delete.")

    class Meta:
        abstract = True