from django.test import TestCase
from django.urls import reverse


class ApiRootTests(TestCase):
    def test_api_root_returns_status_ok(self):
        response = self.client.get(reverse('api-root'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['status'], 'ok')
