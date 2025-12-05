from django.forms import ModelForm, CharField
from apps.common.functions_passwords import valid_passwords
from django.contrib.auth import get_user_model

User = get_user_model()

class CreateUserForm(ModelForm):

    re_password = CharField(max_length=128, required=True, label="Confirmar Contraseña")

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        
        """Valida que las contraseñas coincidan."""
        cleaned_data = super().clean()
        valid_passwords(cleaned_data)
        return cleaned_data

class UpdateUserForm(ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email', 'status', 'biography']