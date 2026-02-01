from django.test import TestCase
from django.db.utils import IntegrityError
from .factories import CategoryFactory, TagFactory

class TestCategoryModel(TestCase):

    factory = CategoryFactory
    name_category = "Test"
    description_category = "testdescription"

    @classmethod
    def setUpTestData(cls):
        cls.category = cls.factory.create(cls.name_category, cls.description_category)

    def test_valid_properties(self):
        self.assertEqual(self.category.name, self.name_category)
        self.assertEqual(self.category.description, self.description_category)
        self.assertIsInstance(self.category.id_category, int)

    def test_slug_is_generated(self):
        self.assertTrue(self.category.slug.islower())
    
    def test_unique_name(self):
        with self.assertRaises(IntegrityError):
            self.factory.create(self.name_category, self.description_category)

    def test_slug_updates_when_name_changes(self):
        self.category.name = "New Category"
        self.category.save()
        self.category.refresh_from_db()

        self.assertEqual(self.category.slug, "new-category")

class TestTagModel(TestCase):

    factory = TagFactory
    name_tag = "Tag"

    @classmethod
    def setUpTestData(cls):
        cls.tag = cls.factory.create(cls.name_tag)
    
    def test_valid_properties(self):
        self.assertEqual(self.tag.name, self.name_tag)
        self.assertIsInstance(self.tag.id_tag, int)

    def test_slug_is_generated(self):
        self.assertTrue(self.tag.slug.islower())
    
    def test_unique_name(self):
        with self.assertRaises(IntegrityError):
            self.factory.create(self.name_tag)

    def test_slug_updates_when_name_changes(self):
        self.tag.name = "New Tag"
        self.tag.save()
        self.tag.refresh_from_db()

        self.assertEqual(self.tag.slug, "new-tag")