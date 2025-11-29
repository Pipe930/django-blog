from django.forms import ModelForm, CharField, ValidationError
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
        password = cleaned_data.get('password')
        re_password = cleaned_data.get('re_password')

        if password != re_password:
            raise ValidationError("Las contraseñas no coinciden.")
        
        if len(password) < 8:
            raise ValidationError("La contraseña debe tener al menos 8 caracteres.")
        
        return cleaned_data

class UpdateUserForm(ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email', 'status', 'biography']