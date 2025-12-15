from django.forms import ModelForm
from .models import Role

class CreateRoleForm(ModelForm):

    class Meta:

        model = Role
        fields = ('name', 'description')