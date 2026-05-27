from django.test import TestCase

from .models import User


class UserModelTest(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(username='tester', email='tester@example.com', password='testpass123')
        self.assertEqual(user.email, 'tester@example.com')
        self.assertTrue(user.check_password('testpass123'))
