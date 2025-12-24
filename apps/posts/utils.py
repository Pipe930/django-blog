from django.db.models import Model
from .models import Reaction

def get_all_value_list(model: Model):
    return model.objects.all().values_list('name', flat=True)

def get_all_reactions(id_user:int, id_post:int):
    return Reaction.objects.filter(user=id_user, post=id_post)