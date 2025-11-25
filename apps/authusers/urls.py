from django.urls import path
from .views import SignInView, LogoutView

urlpatterns = [
    path("login", SignInView.as_view(), name="login"),
    path("logout", LogoutView.as_view(), name="logout")
]