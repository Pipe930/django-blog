
def permissions_context(request):
    if not request.user.is_authenticated:
        return {}

    perms = set(
        request.user.roles
        .values_list("permissions__codename", flat=True)
    )

    return {"user_permissions": perms}