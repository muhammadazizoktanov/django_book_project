from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_year', 'owner', 'is_read')
    search_fields = ('title', 'author')
    list_filter = ('is_read', 'published_year')