from apps.taxonomy.models import Category, Tag
from django.utils.text import slugify
from abc import ABC, abstractmethod


class CategoryFactory(ABC):

    @abstractmethod
    def build(name="Default Category", description=""):
        return Category(name=name, slug=slugify(name), description=description)
    
    @abstractmethod
    def create(name="Default Category", description=""):
        category = CategoryFactory.build(name, description)
        category.save()
        return category
    
class TagFactory(ABC):

    @abstractmethod
    def build(name="Default Tag"):
        return Tag(name=name, slug=slugify(name))
    
    @abstractmethod
    def create(name="Default Tag"):
        tag = TagFactory.build(name)
        tag.save()
        return tag