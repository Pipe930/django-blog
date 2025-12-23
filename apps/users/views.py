from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
from .forms import CreateUserForm, UpdateUserForm
from apps.roles.models import Role
from apps.roles.mixin import PermissionAccessMixin, AdminPanelAccessMixin
from django.utils import timezone
from apps.common.functions_passwords import valid_len_password
import sweetify
import json

User = get_user_model()

class ListUsersView(AdminPanelAccessMixin, PermissionAccessMixin, ListView):
    model = User
    template_name = "users/list_users.html"
    context_object_name = "list_users"
    paginate_by = 10
    permission_codename = ("view_user",)

    def get_queryset(self):
        queryset = self.model.objects.all().order_by("created_at").defer("password")
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(username__icontains=search)

        return queryset

class CreateUserView(AdminPanelAccessMixin, PermissionAccessMixin, CreateView):
    model = User
    template_name = "users/create_user.html"
    form_class = CreateUserForm
    success_url = reverse_lazy("list_users")
    permission_codename = ("add_user",)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "roles": Role.objects.values("id_role", "name")
        })

        return context

    def form_valid(self, form):

        del form.cleaned_data["re_password"]
        valid_len_password(form.cleaned_data.get("password"), form)
        user = self.model.objects.create_user(**form.cleaned_data)
        roles = self.request.POST.get("role_ids")

        if roles:
            ids = json.loads(roles)
            user.roles.set(ids)
            user.save()

        sweetify.success(self.request, 'Usuario creado con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class UpdateUserView(AdminPanelAccessMixin, PermissionAccessMixin, UpdateView):
    model = User
    template_name = "users/update_user.html"
    form_class = UpdateUserForm
    success_url = reverse_lazy("list_users")
    permission_codename = ("change_user",)

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        user_roles = self.get_object().roles.all()
        context.update({
            "roles": Role.objects.all().exclude(id_role__in=user_roles).values("id_role", "name"),
            "user_roles": user_roles
        })

        return context

    def form_valid(self, form):

        user = form.save()
        roles = self.request.POST.get("role_ids")
        if roles:
            ids = json.loads(roles)
            user.roles.set(ids)
            user.save()

        sweetify.success(self.request, 'Usuario actualizado con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class DeleteUserView(AdminPanelAccessMixin, PermissionAccessMixin, DeleteView):
    model = User
    success_url = reverse_lazy("list_users")
    permission_codename = ("delete_user",)

    def post(self, request, pk:int):

        self.get_object().soft_delete()
        sweetify.success(request, 'Usuario eliminado con éxito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class BannedUserView(PermissionAccessMixin, DeleteView):
    model = User
    success_url = reverse_lazy("list_users")
    permission_codename = ("ban_user",)

    def post(self, request):

        user = self.get_object()
        user.status = User.StatusUserChoice.banned
        user.banned_until = timezone.now() + timezone.timedelta(days=30)
        user.save()
        sweetify.success(request, 'Usuario baneado con éxito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)