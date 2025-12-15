from django.urls import path
from .views import ListRolesView, CreateRoleView, UpdateRoleView, DeleteRoleView

urlpatterns = [
    path("", ListRolesView.as_view(), name="list_roles"),
    path("create", CreateRoleView.as_view(), name="create_role"),
    path("update/<int:pk>", UpdateRoleView.as_view(), name="update_role"),
    path("delete/<int:pk>", DeleteRoleView.as_view(), name="delete_role")
]