from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from .forms import QuoteForm
from .services import get_random_quote


@require_http_methods(['GET', 'POST'])
def add_quote(request):
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cytat zostal dodany.')
            return redirect(reverse('quotes:random'))
    else:
        form = QuoteForm()

    context = {
        'form': form,
        'page_title': 'Dodaj cytat',
    }
    return render(request, 'quotes/add_quote.html', context)


@require_http_methods(['GET', 'POST'])
def random_quote(request):
    quote = get_random_quote()
    if quote is None:
        messages.info(request, 'Brak cytatow. Dodaj pierwszy cytat, aby rozpoczac losowanie.')
        return redirect(reverse('quotes:add'))

    if request.method == 'POST':
        # Trigger a fresh draw by redirecting to avoid re-submitting the form on refresh.
        return redirect(reverse('quotes:random'))

    context = {
        'quote': quote,
        'page_title': 'Cytat dnia',
        'current_time': timezone.now(),
    }
    return render(request, 'quotes/random_quote.html', context)
