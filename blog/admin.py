from django.contrib import admin
from .models import BlogPost, Publication

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_published', 'created_at')
    list_filter = ('is_published', 'created_at', 'author')
    search_fields = ('title', 'content', 'author')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('is_published',)

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'is_published')
    list_filter = ('is_published', 'uploaded_at')
    search_fields = ('title', 'description')
    list_editable = ('is_published',)

