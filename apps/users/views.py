from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.http import HttpResponseRedirect
from django.db.models import Q
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
from .forms import CreateUserForm, UpdateUserForm
from .models import User
from django.utils import timezone
from apps.common.functions_passwords import valid_len_password
import sweetify

User = get_user_model()

class ListUsersView(ListView):
    model = User
    template_name = "users/users_list.html"
    context_object_name = "list_users"
    paginate_by = 10

    def get_queryset(self):
        queryset = User.objects.all().order_by("created_at").defer("password")
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(
                Q(username__icontains=search) |
                Q(email__icontains=search)
            )

        return queryset

class CreateUserView(CreateView):
    model = User
    template_name = "users/create_user.html"
    form_class = CreateUserForm
    success_url = reverse_lazy("list_users")

    def form_valid(self, form):

        del form.cleaned_data["re_password"]
        valid_len_password(form.cleaned_data.get("password"), form)
        self.model.objects.create_user(**form.cleaned_data)
        sweetify.success(self.request, 'Usuario creado con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class UpdateUserView(UpdateView):
    model = User
    template_name = "users/update_user.html"
    form_class = UpdateUserForm
    success_url = reverse_lazy("list_users")

    def form_valid(self, form):

        sweetify.success(self.request, 'Usuario actualizado con exito!', persistent='Cerrar')
        return super().form_valid(form)

class DeleteUserView(DeleteView):
    model = User
    success_url = reverse_lazy("list_users")

    def post(self, request, pk:int):

        self.get_object().soft_delete()
        sweetify.success(request, 'Usuario eliminado con éxito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class BannedUserView(DeleteView):
    model = User
    success_url = reverse_lazy("list_users")

    def post(self, request):

        user = self.get_object()
        user.status = User.StatusUserChoice.banned
        user.banned_until = timezone.now() + timezone.timedelta(days=30)
        user.save()
        sweetify.success(request, 'Usuario baneado con éxito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)