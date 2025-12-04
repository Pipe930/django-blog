from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect
from django.views.generic import FormView, RedirectView, CreateView, DetailView
from apps.users.forms import CreateUserForm
from .forms import AuthenticationForm
from django.urls import reverse_lazy
import sweetify

User = get_user_model()

class SignInView(FormView):
    form_class = AuthenticationForm
    template_name = "auth/sign-in.html"
    success_url = reverse_lazy("home")

    def form_valid(self, form):
        username = form.cleaned_data["username"]
        password = form.cleaned_data["password"]
        user_valid = authenticate(username=username, password=password)

        if user_valid is None:
            form.add_error(None, "Usuario o contraseña incorrectos")
            return self.form_invalid(form)
        
        if user_valid.status != User.StatusUserChoice.active:
            form.add_error(None, "La cuenta no está activa. Contacta con el soporte.")
            return self.form_invalid(form)

        login(self.request, user_valid)
        sweetify.success(self.request, "Usuario autenticado con exito")
        return HttpResponseRedirect(self.success_url)

class SignUpView(CreateView):
    model = User
    form_class = CreateUserForm
    template_name = "auth/sign-up.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        del form.cleaned_data["re_password"]
        self.model.objects.create_user(**form.cleaned_data)
        sweetify.success(self.request, "Usuario registrado con exito", persistent='Cerrar')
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