from apps.roles.models import Role

class RoleFactory:

    @classmethod
    def build(cls, name="Default Role", description=""):
        return Role(name=name, description=description)
    
    @classmethod
    def create(cls, name="Default Role", description=""):
        role = cls.build(name, description)
        role.save()
        return role