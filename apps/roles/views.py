from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Role
from .forms import CreateRoleForm
from django.contrib.auth.models import Permission
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
import sweetify
import json

class ListRolesView(ListView):
    model = Role
    queryset = model.objects.all()
    context_object_name = "list_roles"
    template_name = "roles/list_roles.html"
    paginate_by = 10

class CreateRoleView(CreateView):

    model = Role
    form_class = CreateRoleForm
    success_url = reverse_lazy("list_roles")
    template_name = "roles/create_role.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "permissions": Permission.objects.all().values("name", "id")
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
    
class UpdateRoleView(UpdateView):

    model = Role
    form_class = CreateRoleForm
    template_name = "roles/update_role.html"
    success_url = reverse_lazy("list_roles")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        role_permissions = self.get_object().permissions.all()
        context.update({
            "permissions": Permission.objects.all().values("name", "id").exclude(id__in=role_permissions),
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

class DeleteRoleView(DeleteView):

    model = Role
    success_url = reverse_lazy("list_roles")

    def post(self, request, *args, **kwargs):

        role = self.get_object()
        role.permissions.clear()
        role.delete()

        sweetify.success(request, 'Rol eliminado con exito', persistent='Cerrar')
        return HttpResponseRedirect(self.success_url)

