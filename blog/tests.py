from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Review


class BlogTests(TestCase):
    url = reverse('blog:reviews')
    data = {'full_name': 'Анна Иванова', 'email': 'anna@example.org',
            'text': 'Увидела закат с лестницы!'}

    def test_pages(self):
        for url in ['/', '/about/', '/posts/river/', '/posts/park/',
                    '/posts/roofs/', self.url]:
            with self.subTest(url=url):
                self.assertTemplateUsed(self.client.get(url), 'blog/base.html')
        self.assertEqual(self.client.get('/posts/missing/').status_code, 404)

    def test_required_fields_and_email(self):
        for field in self.data:
            response = self.client.post(self.url, {**self.data, field: ' '})
            self.assertIn(field, response.context['form'].errors)
        self.client.post(self.url, {**self.data, 'email': 'invalid'})
        self.assertFalse(Review.objects.exists())

    def test_moderation(self):
        response = self.client.post(self.url, {**self.data, 'is_verified': 'on'}, follow=True)
        self.assertRedirects(response, self.url)
        review = Review.objects.get()
        self.assertFalse(review.is_verified)
        self.assertNotContains(response, review.text)

        admin = get_user_model().objects.create_superuser(username='moderator')
        self.client.force_login(admin)
        edit = reverse('admin:blog_review_change', args=[review.pk])
        response = self.client.post(edit, {**self.data, 'is_verified': 'on', '_save': '1'})
        self.assertEqual(response.status_code, 302)
        self.client.logout()
        page = self.client.get(self.url)
        self.assertContains(page, review.text)
        self.assertContains(page, review.full_name)
        self.assertNotContains(page, review.email)
        review.is_verified = False
        review.save()
        self.assertNotContains(self.client.get(self.url), review.text)
