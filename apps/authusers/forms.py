from django.forms import Form, CharField

class AuthenticationForm(Form):
    username = CharField(max_length=60, required=True)
    password = CharField(max_length=255, required=True)