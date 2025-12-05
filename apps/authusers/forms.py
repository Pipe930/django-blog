from django.forms import Form, CharField
from apps.common.functions_passwords import valid_passwords

class AuthenticationForm(Form):
    username = CharField(max_length=60, required=True)
    password = CharField(max_length=255, required=True)

class ResetPasswordForm(Form):

    new_password = CharField(max_length=128, required=True)
    re_new_password = CharField(max_length=128, required=True)

    def clean(self):
        cleaned_data = super().clean()
        valid_passwords(cleaned_data)
        return cleaned_data

class ChangePasswordForm(Form):

    old_password = CharField(max_length=128, required=True)
    new_password = CharField(max_length=128, required=True)
    re_new_password = CharField(max_length=128, required=True)

    def clean(self):
        cleaned_data = super().clean()
        valid_passwords(cleaned_data)
        return cleaned_data