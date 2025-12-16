from apps.users.models import User
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
import sweetify


class PermissionValidMixin:
    """
    Mixin para validar permisos basados en Roles -> auth.Permission
    """

    permission_codename = None

    def get_object_user(self, pk: int) -> User:
        return get_object_or_404(User, pk=pk)

    def get_permission_codename(self) -> str:
        if self.permission_codename is None:
            raise AttributeError(
                "Debes definir 'permission_codename' en la vista"
            )
        return self.permission_codename

    def user_has_permission(self, user: User) -> bool:

        list_codename = self.get_permission_codename()

        if type(list_codename) != tuple:
            raise AttributeError(
                "El atributo 'permission_codename' tiene que ser una tupla"
            )
        
        for codename in list_codename:

            if user.roles.filter(
                permissions__codename=codename
            ).exists():
                return True
        
        return False

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect(reverse_lazy("login"))

        if self.user_has_permission(request.user):
            return super().dispatch(request, *args, **kwargs)

        sweetify.error(request, title="Acceso Denegado", text="No cuentas con los permisos requeridos para poder acceder a este apartado", persistent="Cerrar")
        return redirect(reverse_lazy("login"))