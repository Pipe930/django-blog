from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.http import HttpResponseRedirect
from django.views.generic import FormView, RedirectView
from .forms import AuthenticationForm
from django.urls import reverse_lazy
import sweetify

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

        login(self.request, user_valid)
        sweetify.success(self.request, "Usuario autenticado con exito")
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class LogoutView(RedirectView):
    url = reverse_lazy("home")

    def get(self, request):
        if not request.user.is_authenticated:
            return HttpResponseRedirect(self.url)
        
        logout(request)
        return HttpResponseRedirect(self.url)