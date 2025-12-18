from django.views.generic import CreateView, UpdateView, DeleteView, TemplateView
from django.core.paginator import Paginator
from .models import Role
from .forms import CreateRoleForm, CreatePermissionForm
from .mixin import PermissionValidMixin
from django.contrib.auth.models import Permission
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
import sweetify
import json

class RolesPermissionsView(PermissionValidMixin, TemplateView):
    template_name = "roles/list_roles_permissions.html"
    permission_codename = ("view_role", "view_permission")
    paginate_roles_by = 10
    paginate_permissions_by = 10

    def user_has_permission(self, user):
        self.can_view_roles = user.roles.filter(
            permissions__codename="view_role"
        ).exists()

        self.can_view_permissions = user.roles.filter(
            permissions__codename="view_permission"
        ).exists()

        return self.can_view_roles or self.can_view_permissions

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        tab = self.request.GET.get("tab")
        
        if tab == "permissions" and self.can_view_permissions:
            active_tab = "permissions"
        elif self.can_view_roles:
            active_tab = "roles"
        else:
            active_tab = "permissions"

        context["active_tab"] = active_tab
        context["can_view_roles"] = self.can_view_roles
        context["can_view_permissions"] = self.can_view_permissions

        # ---------- ROLES ----------
        if self.can_view_roles:
            roles_qs = Role.objects.values("id_role", "name", "description").order_by("name")
            page_number = self.request.GET.get("roles_page")

            paginator = Paginator(roles_qs, self.paginate_roles_by)
            roles_page = paginator.get_page(page_number)

            context.update({
                "list_roles": roles_page
            })

        # ---------- PERMISOS ----------
        if self.can_view_permissions:
            perms_qs = Permission.objects.select_related("content_type")
            page_number = self.request.GET.get("perms_page")

            paginator = Paginator(perms_qs, self.paginate_permissions_by)
            perms_page = paginator.get_page(page_number)

            context.update({
                "list_permissions": perms_page
            })

        return context

class CreateRoleView(PermissionValidMixin, CreateView):

    model = Role
    form_class = CreateRoleForm
    success_url = reverse_lazy("list_roles")
    template_name = "roles/create_role.html"
    permission_codename = ("add_role",)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "permissions": Permission.objects.values("name", "id")
        })
        return context
    

    def form_valid(self, form):

        role = form.save()
        permissions = self.request.POST.get("permission_ids")

        if permissions:
            ids = json.loads(permissions)
            role.permissions.set(ids)
            role.save()

        sweetify.success(self.request, 'Rol creado con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)
    
class UpdateRoleView(PermissionValidMixin, UpdateView):

    model = Role
    form_class = CreateRoleForm
    template_name = "roles/update_role.html"
    success_url = reverse_lazy("list_roles")
    permission_codename = ("change_role",)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        role_permissions = self.get_object().permissions.all()
        context.update({
            "permissions": Permission.objects.values("name", "id").exclude(id__in=role_permissions),
            "role_permissions": role_permissions
        })
        return context
    
    def form_valid(self, form):

        role = form.save()
        permissions = self.request.POST.get("permission_ids")

        if permissions:
            ids = json.loads(permissions)
            role.permissions.set(ids)
            role.save()

        sweetify.success(self.request, 'Rol actualizado con exito!', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

class DeleteRoleView(PermissionValidMixin, DeleteView):

    model = Role
    success_url = reverse_lazy("list_roles")
    permission_codename = ("delete_role",)

    def post(self, request, *args, **kwargs):

        role = self.get_object()
        role.permissions.clear()
        role.delete()

        sweetify.success(request, 'Rol eliminado con exito', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)
    
class CreatePermissionView(CreateView):
    model = Permission
    form_class = CreatePermissionForm
    template_name = "roles/create_permission.html"
    success_url = reverse_lazy("list_roles_permissions")

    def form_valid(self, form):
        sweetify.success(self.request, 'Permiso creado con exito!', persistent='Cerrar')
        return super().form_valid(form)
    
class UpdatePermissionView(UpdateView):
    model = Permission
    form_class = CreatePermissionForm
    template_name = "roles/update_permission.html"
    success_url = reverse_lazy("list_roles_permissions")

    def form_valid(self, form):
        sweetify.success(self.request, 'Permiso actualizado con exito!', persistent='Cerrar')
        return super().form_valid(form)

