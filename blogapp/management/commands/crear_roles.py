from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from blogapp.models import Post, Comentario


class Command(BaseCommand):
    help = "Crea los grupos y permisos del proyecto (Miembro y Colaborador)"

    def handle(self, *args, **kwargs):
        # Crear grupos
        miembro, _ = Group.objects.get_or_create(name="Miembro")
        colaborador, _ = Group.objects.get_or_create(name="Colaborador")

        # Permisos para Miembro
        permisos_miembro = [
            Permission.objects.get(codename="add_comentario"),
        ]

        # Permisos para Colaborador
        permisos_colaborador = [
            Permission.objects.get(codename="add_post"),
            Permission.objects.get(codename="change_post"),
            Permission.objects.get(codename="delete_post"),
            Permission.objects.get(codename="add_comentario"),
            Permission.objects.get(codename="change_comentario"),
            Permission.objects.get(codename="delete_comentario"),
        ]

        miembro.permissions.set(permisos_miembro)
        colaborador.permissions.set(permisos_colaborador)

        self.stdout.write(self.style.SUCCESS("Grupos y permisos creados correctamente."))
