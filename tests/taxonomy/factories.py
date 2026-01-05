from apps.taxonomy.models import Category, Tag

class CategoryFactory:

    @classmethod
    def build(cls, name="Default Category", description=""):
        return Category(name=name, slug=name, description=description)
    
    @classmethod
    def create(cls, name="Default Category", description=""):
        category = cls.build(name, description)
        category.save()
        return category

    @classmethod
    def create_bulk(cls, list_categories):
        categories = [cls.build(cat["name"], cat.get("description", "")) for cat in list_categories]
        Category.objects.bulk_create(categories)

class TagFactory:

    @classmethod
    def build(cls, name="Default Tag"):
        return Tag(name=name, slug=name)
    
    @classmethod
    def create(cls, name="Default Tag"):
        tag = TagFactory.build(name)
        tag.save()
        return tag