from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser
from apps.common.models import BaseModel, SoftDeleteModel
from apps.common.managers import SoftDeleteManager
from apps.roles.models import Role

class UserManager(SoftDeleteManager, BaseUserManager):

    def _create_user(self, username, email, password, **extra_fields):

        #The user model is instantiated
        user = self.model(
            username = username,
            email = self.normalize_email(email),
            **extra_fields
        )

        user.set_password(password)
        user.save(using = self.db)

        return user
    
    def create_user(self, username, email, password=None, **extra_fields):
        return self._create_user(username, email, password, **extra_fields)

# User Model
class User(AbstractBaseUser, BaseModel, SoftDeleteModel):

    class StatusUserChoice(models.TextChoices):
        active = "ACTIVO"
        inactive = "INACTIVO"
        suspended = "SUSPENDIDO"
        banned = "BANEADO"

    username = models.CharField(max_length=60, unique=True)
    email = models.EmailField(max_length=255, unique=True, null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    is_anonymous = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=StatusUserChoice.choices, default=StatusUserChoice.active)
    banned_until = models.DateTimeField(null=True, blank=True)
    biography = models.TextField(blank=True, null=True)
    roles = models.ManyToManyField(Role, related_name="roles")
    objects = UserManager()
    all_objects = models.Manager()

    @property
    def is_admin(self):
        return self.roles.filter(name="ADMIN").exists()
    
    @property
    def is_staff(self):
        return self.roles.filter(name="STAFF").exists()
    
    @property
    def is_publisher(self):
        return self.roles.filter(name="PUBLISHER").exists()

    class Meta:
        db_table = "user"
        verbose_name = "user"
        verbose_name_plural = "users"

    USERNAME_FIELD = "username"

    def __str__(self) -> str:
        return self.username