from django.urls import path
from .views import ListRolesView, CreateRoleView, UpdateRoleView

urlpatterns = [
    path("", ListRolesView.as_view(), name="list_roles"),
    path("create", CreateRoleView.as_view(), name="create_role"),
    path("update/<int:pk>", UpdateRoleView.as_view(), name="update_role")
]