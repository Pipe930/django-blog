from django.forms import Form, CharField, ModelForm
from apps.common.functions_passwords import valid_passwords
from django.contrib.auth import get_user_model

User = get_user_model()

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
    
class UpdateProfileForm(ModelForm):

    class Meta:

        model = User
        fields = ("username", "email", "biography")

class VerifyOTPForm(Form):

    otp = CharField(max_length=6, required=True)