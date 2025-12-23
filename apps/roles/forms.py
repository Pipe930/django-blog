from django.forms import ModelForm
from .models import Role
from django.contrib.auth.models import Permission

class CreateRoleForm(ModelForm):

    class Meta:

        model = Role
        fields = ('name', 'required_otp', 'description')

class CreatePermissionForm(ModelForm):

    class Meta:

        model = Permission
        fields = ('name', 'content_type', 'codename')