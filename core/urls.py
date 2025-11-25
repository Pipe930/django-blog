from django.urls import path, include
from django.views.generic import TemplateView

adminUrls = [
    path("dashboard/", TemplateView.as_view(template_name="dashboard.html"), name="dashboard"),
    path("users/", include("apps.users.urls"))
]

urlpatterns = [
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
    path("admin/", include(adminUrls)),
    path("auth/", include("apps.authusers.urls"))
]
