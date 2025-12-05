from django.forms import ValidationError, Form

def valid_len_password(password: str, form: Form):

    if len(password) < 8:
        form.add_error(None, "La contraseña tiene que tener minimo 8 caracteres")
        return form.form_invalid(form)

def valid_passwords(cleaned_data: dict):
    new_password = cleaned_data.get('new_password')
    re_new_password = cleaned_data.get('re_new_password')

    if new_password != re_new_password:
        raise ValidationError("Las contraseñas no coinciden.")