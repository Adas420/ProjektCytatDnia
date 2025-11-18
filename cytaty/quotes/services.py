import random
from typing import Optional

from .models import Quote


def get_random_quote() -> Optional[Quote]:
    """Return a random Quote instance or None when no quotes exist."""
    count = Quote.objects.count()
    if count == 0:
        return None

    random_index = random.randint(0, count - 1)
    return Quote.objects.all()[random_index]
