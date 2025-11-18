from django.test import TestCase
from django.urls import reverse

from .models import Quote
from .services import get_random_quote


class QuoteModelTest(TestCase):
    def test_string_representation_includes_author(self):
        quote = Quote.objects.create(author='Autor Testowy', content='To jest tresc testowego cytatu.')

        result = str(quote)

        self.assertIn('Autor Testowy', result)
        self.assertTrue(result)


class RandomQuoteServiceTest(TestCase):
    def test_returns_none_when_no_quotes(self):
        self.assertIsNone(get_random_quote())

    def test_returns_quote_when_available(self):
        Quote.objects.create(author='Autor', content='Tresc cytatu.')

        random_quote = get_random_quote()

        self.assertIsInstance(random_quote, Quote)


class QuotesViewsTest(TestCase):
    def test_add_quote_creates_record(self):
        form_data = {'author': 'Autor', 'content': 'Tresc cytatu.'}

        response = self.client.post(reverse('quotes:add'), data=form_data, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Quote.objects.count(), 1)

    def test_random_quote_redirects_when_empty(self):
        response = self.client.get(reverse('quotes:random'))

        self.assertRedirects(response, reverse('quotes:add'))

    def test_random_quote_page_renders(self):
        Quote.objects.create(author='Autor', content='Tresc cytatu.')

        response = self.client.get(reverse('quotes:random'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Losuj ponownie')
