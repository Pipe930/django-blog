from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.http import HttpResponseRedirect
from django.db.models import Q
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
from .forms import CreateUserForm, UpdateUserForm
from .models import User
import sweetify

User = get_user_model()

class ListUsersView(ListView):
    model = User
    template_name = "users/users_list.html"
    context_object_name = "list_users"
    queryset = User.objects.all().order_by("create_at")
    paginate_by = 10

    def get_queryset(self):
        queryset = User.objects.all().order_by("create_at")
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
        self.model.objects.create_user(**form.cleaned_data)
        sweetify.success(self.request, 'Usuario creado con exito!', persistent='Cerrar')
        return super().form_valid(form)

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

    def post(self, request, *args, **kwargs):

        self.get_object().soft_delete()
        sweetify.success(request, 'Usuario eliminado con éxito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)