from django.urls import path
from .views import (
    SignInView, 
    SignUpView, 
    LogoutView, 
    ForgotPasswordView, 
    ResetPasswordConfirmView, 
    ChangePasswordView, 
    DeleteAccountView,
    VerifyOTPView
)

urlpatterns = [
    path("login", SignInView.as_view(), name="login"),
    path("logout", LogoutView.as_view(), name="logout"),
    path("register", SignUpView.as_view(), name="register"),
    path("forgot-password", ForgotPasswordView.as_view(), name="forgot_password"),
    path("reset-password/<uidb64>/<token>", ResetPasswordConfirmView.as_view(), name="reset_password_confirm"),
    path("change-password", ChangePasswordView.as_view(), name="change_password"),
    path("delete/account/<int:pk>", DeleteAccountView.as_view(), name="delete_account"),
    path("verify-otp", VerifyOTPView.as_view(), name="verify_otp")
]