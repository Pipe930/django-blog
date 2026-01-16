from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser
from apps.common.models import BaseModel, SoftDeleteModel
from apps.common.managers import SoftDeleteManager
from apps.roles.models import Role
from django.utils import timezone
from hashlib import sha256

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
    status = models.CharField(max_length=20, choices=StatusUserChoice.choices, default=StatusUserChoice.active)
    banned_until = models.DateTimeField(null=True, blank=True)
    biography = models.TextField(blank=True, null=True)
    roles = models.ManyToManyField(Role, related_name="roles")
    objects = UserManager()
    all_objects = models.Manager()

    def ban(self, days:int = 30) -> None:
        self.banned_until = timezone.now() + timezone.timedelta(days=days)
        self.status = self.StatusUserChoice.banned
        self.save(update_fields=["banned_until", "status"])

    @property
    def is_access_admin(self) -> bool:
        return self.roles.filter(permissions__codename="access_adminpanel").exists()

    class Meta:
        db_table = "user"
        verbose_name = "User"
        verbose_name_plural = "Users"

    USERNAME_FIELD = "username"

    def __str__(self) -> str:
        return self.username

class EmailOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code_hash = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    attempts = models.PositiveSmallIntegerField(default=0)
    is_used = models.BooleanField(default=False)

    class Meta:
        db_table = "email_otp"
        verbose_name = "EmailOTP"
        verbose_name_plural = "EmailOTP"

    def is_expired(self) -> bool:
        return timezone.now() > self.created_at + timezone.timedelta(minutes=10)

    def check_code(self, raw_code):
        hashed = sha256(raw_code.encode()).hexdigest()
        return hashed == self.code_hash