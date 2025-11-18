from django.db import models


class Quote(models.Model):
    author = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Cytat'
        verbose_name_plural = 'Cytaty'

    def __str__(self) -> str:
        return f'{self.author}: {self.content[:50]}'
