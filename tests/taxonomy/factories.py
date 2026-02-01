from apps.taxonomy.models import Category, Tag
from typing import Iterable

class CategoryFactory:

    @classmethod
    def build(cls, name="Default Category", description="") -> Category:
        return Category(name=name, slug=name, description=description)
    
    @classmethod
    def create(cls, name="Default Category", description="") -> Category:
        category = cls.build(name, description)
        category.save()
        return category

    @classmethod
    def create_bulk(cls, data: Iterable[dict]):
        categories = [cls.build(**item) for item in data]
        Category.objects.bulk_create(categories)

class TagFactory:

    @classmethod
    def build(cls, name="Default Tag"):
        return Tag(name=name)
    
    @classmethod
    def create(cls, name="Default Tag"):
        tag = TagFactory.build(name)
        tag.save()
        return tag