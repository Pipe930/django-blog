from django.test import TestCase
from .factories import RoleFactory
from django.db.utils import IntegrityError

class TestRoleModel(TestCase):

    factory = RoleFactory
    data_test = {
        "name": "Admin",
        "description": "Role for admin users"
    }

    @classmethod
    def setUpTestData(cls):
        cls.role = cls.factory.create(
            name=cls.data_test.get("name"),
            description=cls.data_test.get("description")
        )

    def test_valid_properties(self):
        self.assertEqual(self.role.name, self.data_test.get("name").upper())
        self.assertEqual(self.role.description, self.data_test.get("description"))
        self.assertFalse(self.role.required_otp)
        self.assertIsNotNone(self.role.permissions)
        self.assertIsInstance(self.role.id_role, int)

    def test_unique_name(self):
        with self.assertRaises(IntegrityError):
            self.factory.create(name = self.data_test.get("name"))