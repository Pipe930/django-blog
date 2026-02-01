from django.test import TestCase
from .factories import UserFactory
from django.db.utils import IntegrityError
from apps.users.models import User

class TestUserModel(TestCase):

    factory = UserFactory
    data_test = {
        "username": "usernametest",
        "email": "emailtest@gmail.com",
        "password": "password1234",
        "biography": "biography test"
    }

    @classmethod
    def setUpTestData(cls):
        cls.user = cls.factory.create(
            username=cls.data_test.get("username"),
            email=cls.data_test.get("email"),
            password=cls.data_test.get("password"),
            biography=cls.data_test.get("biography"))

    def test_valid_properties(self):
        self.assertEqual(self.user.username, self.data_test.get("username"))
        self.assertEqual(self.user.email, self.data_test.get("email"))
        self.assertEqual(self.user.biography, self.data_test.get("biography"))
        self.assertIsInstance(self.user.id, int)
    
    def test_email_is_verified_false(self):
        self.assertFalse(self.user.is_verified)
    
    def test_status_is_acive(self):
        self.assertEqual(self.user.status, User.StatusUserChoice.active)

    def test_unique_email(self):
        with self.assertRaises(IntegrityError):
            self.factory.create(email=self.data_test.get("email"))
    
    def test_unique_username(self):
        with self.assertRaises(IntegrityError):
            self.factory.create(username=self.data_test.get("username"))
    
    def test_ban_user(self):
        self.user.ban()
        self.assertEqual(self.user.status, User.StatusUserChoice.banned)
        self.assertIsNotNone(self.user.banned_until)