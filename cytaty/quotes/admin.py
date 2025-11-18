from django.contrib import admin

from .models import Quote


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('author', 'short_content', 'created_at')
    search_fields = ('author', 'content')
    list_filter = ('created_at',)
    ordering = ('-created_at',)

    def short_content(self, obj):
        return (obj.content[:75] + '...') if len(obj.content) > 75 else obj.content

    short_content.short_description = 'Tresc'
