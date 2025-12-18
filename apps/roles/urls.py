from django.urls import path
from .views import RolesPermissionsView, CreateRoleView, UpdateRoleView, DeleteRoleView, CreatePermissionView, UpdatePermissionView

urlpatterns = [
    path("", RolesPermissionsView.as_view(), name="list_roles_permissions"),
    path("role/create", CreateRoleView.as_view(), name="create_role"),
    path("role/update/<int:pk>", UpdateRoleView.as_view(), name="update_role"),
    path("role/delete/<int:pk>", DeleteRoleView.as_view(), name="delete_role"),
    path("permission/create", CreatePermissionView.as_view(), name="create_permission"),
    path("permission/update/<int:pk>", UpdatePermissionView.as_view(), name="update_permission"),
]