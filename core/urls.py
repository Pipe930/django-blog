from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from apps.posts.urls import urlspublics
from apps.authusers.views import ProfileView, UpdateProfileView
from .views import HomeView, AboutView, DashboardView

adminUrls = [
    path("dashboard", DashboardView.as_view(), name="dashboard"),
    path("users/", include("apps.users.urls")),
    path("posts/", include("apps.posts.urls")),
    path("", include("apps.taxonomy.urls")),
    path("roles-permissions/", include("apps.roles.urls"))
]

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("about", AboutView.as_view(), name="about"),
    path("admin/", include(adminUrls)),
    path("auth/", include("apps.authusers.urls")),
    path("posts/", include(urlspublics)),
    path("profile", ProfileView.as_view(), name="profile"),
    path("update-profile/<str:username>", UpdateProfileView.as_view(), name="update_profile"),
    path("ckeditor5/", include('django_ckeditor_5.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)