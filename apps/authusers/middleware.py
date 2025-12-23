from django.shortcuts import redirect

class RoleOTPRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = request.user

        if user.is_authenticated:
            requires_otp = user.roles.filter(required_otp=True).exists()
            verified = request.session.get("otp_verified")

            if requires_otp and not verified:
                if request.path not in ["/verify-otp/", "/logout/"]:
                    return redirect("verify_otp")

        return self.get_response(request)