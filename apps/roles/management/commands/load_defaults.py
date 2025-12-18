from django.core.management.base import BaseCommand
from apps.roles.models import Role

class Command(BaseCommand):
    help = "Carga datos por defecto en la base de datos"

    def handle(self, *args, **kwargs):
        default_roles = [
            {"name": "ADMIN", "description": "Administrador del sistema"},
            {"name": "STAFF", "description": "Modera y controla el contenido del sitio"},
            {"name": "USER", "description": "Usuario por defecto"},
            {"name": "PUBLISHER", "description": "Administra y crea las publicacion o contenido del sitio"},
        ]

        for role_data in default_roles:
            role, created = Role.objects.get_or_create(
                name=role_data.get("name"),
                defaults={"description": role_data.get("description")},
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Rol Creado: {role.name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Ya existía: {role.name}"))

        self.stdout.write(self.style.SUCCESS("Datos por defecto cargados correctamente."))