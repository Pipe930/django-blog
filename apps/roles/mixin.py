from apps.users.models import User
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
import sweetify

def is_user_authenticated(user: User):
    if not user.is_authenticated:
        return redirect(reverse_lazy("login"))

class PermissionAccessMixin:
    """
    Mixin para validar permisos basados en Roles -> auth.Permission
    """

    permission_codename = None
    permission_logic = "OR"

    def get_object_user(self, pk: int) -> User:
        return get_object_or_404(User, pk=pk)

    def get_permission_codename(self) -> str:
        if not self.permission_codename:
            raise AttributeError(
                "Debes definir 'permission_codename' en la vista"
            )

        if not isinstance(self.permission_codename, tuple):
            raise AttributeError(
                "'permission_codename' debe ser una tupla"
            )
        
        return self.permission_codename
    

    def get_permission_logic(self) -> str:
        logic = self.permission_logic.upper()

        if logic not in ("AND", "OR"):
            raise AttributeError(
                "'permission_logic' debe ser 'AND' u 'OR'"
            )

        return logic

    def user_has_permission(self, user: User) -> bool:

        list_codename = self.get_permission_codename()
        logic = self.get_permission_logic()

        user_permissions = set(
            user.roles.values_list("permissions__codename", flat=True)
        )

        checks = [codename in user_permissions for codename in list_codename]

        if logic == "AND":
            return all(checks)

        return any(checks)

    def dispatch(self, request, *args, **kwargs):
        is_user_authenticated(request.user)

        if self.user_has_permission(request.user):
            return super().dispatch(request, *args, **kwargs)

        sweetify.error(request, title="Acceso Denegado", text="No cuentas con los permisos requeridos para poder acceder a este apartado", persistent="Cerrar")
        return redirect(reverse_lazy("login"))

class AdminPanelAccessMixin:
    """
    Permite acceso al panel admin solo si el usuario
    tiene el permiso 'access_admin_panel'
    """

    def dispatch(self, request, *args, **kwargs):
        is_user_authenticated(request.user)

        has_access = request.user.roles.filter(
            permissions__codename="access_adminpanel"
        ).exists()

        if not has_access:
            sweetify.error(
                request,
                title="Acceso restringido",
                text="No tienes permisos para acceder al panel de administración",
                persistent="Cerrar",
            )
            return redirect(reverse_lazy("home"))

        return super().dispatch(request, *args, **kwargs)