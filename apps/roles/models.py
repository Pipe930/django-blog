from django.db import models
from django.contrib.auth.models import Permission

class Role(models.Model):

    id_role = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=60, unique=True)
    required_otp = models.BooleanField(default=False)
    description = models.TextField(null=True, blank=True)
    permissions = models.ManyToManyField(Permission, related_name="permissions")

    class Meta:
        db_table = "role"
        verbose_name = "Role"
        verbose_name_plural = "Roles"

    def save(self, *args, **kwargs):
        self.name = self.name.upper()
        super().save(*args, **kwargs)