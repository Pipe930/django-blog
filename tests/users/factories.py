from apps.users.models import User

class UserFactory:

    @classmethod
    def build(cls, username="test", email="test@gmail.com", status=User.StatusUserChoice.active, biography="This is a test user"):
        return User(username=username, email=email, status=status, biography=biography)
    
    @classmethod
    def create(cls, username="test", email="test@gmail.com", password="test1234", status=User.StatusUserChoice.active, biography="This is a test user") -> User:
        return User.objects.create_user(username=username, email=email, password=password, status=status, biography=biography)