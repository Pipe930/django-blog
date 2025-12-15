from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from django.views.generic import TemplateView
from apps.posts.urls import urlspublics
from apps.authusers.views import ProfileView, UpdateProfileView

adminUrls = [
    path("dashboard", TemplateView.as_view(template_name="dashboard.html"), name="dashboard"),
    path("users/", include("apps.users.urls")),
    path("posts/", include("apps.posts.urls")),
    path("", include("apps.taxonomy.urls")),
    path("roles/", include("apps.roles.urls"))
]

urlpatterns = [
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
    path("admin/", include(adminUrls)),
    path("auth/", include("apps.authusers.urls")),
    path("posts/", include(urlspublics)),
    path("profile", ProfileView.as_view(), name="profile"),
    path("update-profile/<str:username>", UpdateProfileView.as_view(), name="update_profile"),
    path("ckeditor5/", include('django_ckeditor_5.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root = settings.STATIC_ROOT)