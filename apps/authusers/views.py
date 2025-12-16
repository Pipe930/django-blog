from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import PasswordResetForm
from django.http import HttpResponseRedirect, Http404
from django.views.generic import FormView, RedirectView, CreateView, DetailView, UpdateView, DeleteView
from apps.users.forms import CreateUserForm
from apps.roles.models import Role
from .forms import AuthenticationForm, ResetPasswordForm, ChangePasswordForm, UpdateProfileForm
from django.urls import reverse_lazy
from django.template.loader import render_to_string
from django.core.mail import send_mail, BadHeaderError
from django.contrib.auth.tokens import default_token_generator
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from apps.common.functions_passwords import valid_len_password
import sweetify

User = get_user_model()

class SignInView(FormView):
    form_class = AuthenticationForm
    template_name = "auth/sign-in.html"
    success_url = reverse_lazy("home")

    def get_success_url(self, user):

        if user.roles.filter(name__iexact="admin").exists() or user.roles.filter(name__iexact="staff").exists():
            return reverse_lazy("dashboard")

        return self.success_url

    def form_valid(self, form):
        username = form.cleaned_data["username"]
        password = form.cleaned_data["password"]
        user_valid = authenticate(username=username, password=password)

        if user_valid is None:
            form.add_error(None, "Credenciales invalidas intentelo de nuevo")
            return self.form_invalid(form)
        
        if user_valid.status != User.StatusUserChoice.active:
            form.add_error(None, "La cuenta no está activa. Contacta con el soporte.")
            return self.form_invalid(form)

        login(self.request, user_valid)
        sweetify.success(self.request, title="Usuario Autenticado", text=f"Usuario autenticado con exito bienvenido {user_valid.username}", persistent='Cerrar')
        return HttpResponseRedirect(self.get_success_url(user_valid))

class SignUpView(CreateView):
    model = User
    form_class = CreateUserForm
    template_name = "auth/sign-up.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        del form.cleaned_data["re_password"]
        new_user = self.model.objects.create_user(**form.cleaned_data)
        role = Role.objects.filter(name="USER")
        new_user.roles.add(role)
        new_user.save()
        sweetify.success(self.request, "Usuario registrado con exito", persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)
    
class ForgotPasswordView(FormView):
    form_class = PasswordResetForm
    template_name = "auth/forgot_password.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):

        email = form.cleaned_data.get("email")
        user_valid = User.objects.filter(email=email).first()

        if not user_valid:
            form.add_error(None, "No existe una cuenta asociada a ese correo electrónico.")
            return self.form_invalid(form)
        
        subject = "Restablecimiento de contraseña"
        email_template_name = "auth/password_reset_email.html"
        parametres = {
            "email": email,
            "domain": "localhost:8000",
            "site_name": "clon4chan",
            "uid": urlsafe_base64_encode(force_bytes(user_valid.pk)),
            "token": default_token_generator.make_token(user_valid),
            "protocol": "http",
        }

        body = render_to_string(email_template_name, parametres)

        try:
            send_mail(subject, body, None, [user_valid.email], fail_silently=False)
        except BadHeaderError:
            form.add_error(None, "Se ha producido un error al enviar el correo electrónico.")
            return self.form_invalid(form)
        
        sweetify.success(self.request, title="Correo Envíado", text="Se envio un correo electronico con un link para resetear tu contraseña", persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class ResetPasswordConfirmView(FormView):
    form_class = ResetPasswordForm
    template_name = "auth/reset_password_confirm.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):

        new_password = form.cleaned_data.get("new_password")
        uidb64 = self.kwargs.get("uidb64")
        token = self.kwargs.get("token")

        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.filter(pk=uid).first()

        if user is None and not default_token_generator.check_token(user, token):
            form.add_error(None, "El enlace de restablecimiento de contraseña no es válido.")
            return self.form_invalid(form)
        
        valid_len_password(new_password, form)

        user.set_password(new_password)
        user.save()
        sweetify.success(self.request, title="Contraseña Reestablecida", text="Tu contraseña a sido reestablecida con exito.", persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)
    
class ChangePasswordView(LoginRequiredMixin, FormView):
    form_class = ChangePasswordForm
    template_name = "auth/change_password.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):

        old_password = form.cleaned_data.get("old_password")
        new_password = form.cleaned_data.get("new_password")
        user = self.request.user

        if not user.check_password(old_password):
            form.add_error(None, "La contraseña ingresada no es valida.")
            return self.form_invalid(form)
        
        valid_len_password(new_password, form)

        user.set_password(new_password)
        user.save()
        logout(self.request)
        sweetify.success(self.request, title="Contraseña Cambiada", text="Tu contraseña a sido cambida con exito, tendras que volver a iniciar sesión", persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class LogoutView(LoginRequiredMixin, RedirectView):
    url = reverse_lazy("home")

    def get(self, request):
        if not request.user.is_authenticated:
            return HttpResponseRedirect(self.url)
        
        logout(request)
        return HttpResponseRedirect(self.url)
    
class ProfileView(LoginRequiredMixin, DetailView):

    model = User
    template_name = "pages/profile.html"
    context_object_name = "user_profile"

    def get_object(self, queryset=None):
        return self.request.user
    
class UpdateProfileView(LoginRequiredMixin, UpdateView):

    model = User
    form_class = UpdateProfileForm
    template_name = "pages/update_profile.html"
    success_url = reverse_lazy("profile")

    def get_object(self, queryset=None):
        username = self.kwargs.get("username")
        try:
            user = self.model.objects.get(username=username)
        except User.DoesNotExist:
            raise Http404
        return user

    def form_valid(self, form):
        sweetify.success(self.request, title="Perfil Actualizado", text="Tu perfil a sido actualizado con exito.", persistent='Cerrar')
        return super().form_valid(form)
    
class DeleteAccountView(LoginRequiredMixin, DeleteView):
    model = User
    success_url = reverse_lazy("home")

    def post(self, request, *args, **kwargs):

        user = self.get_object()
        password_form = request.POST.get("password_delete")

        if not user.check_password(password_form):
            sweetify.error(request, title="Error", text="La contraseña ingresada es incorrecta", persistent='Cerrar')
            return HttpResponseRedirect(reverse_lazy("profile"))
        
        user.status = User.StatusUserChoice.inactive
        user.save()
        user.soft_delete()
        logout(request)
        sweetify.success(request, title="Cuenta Eliminada", text="Tu cuenta a sido eliminada con exito.", persistent='Cerrar')

        return HttpResponseRedirect(self.success_url)