from django.contrib import admin
from .models import Category, Paper

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Paper)
class PaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'upload_date', 'uploaded_by')
    list_filter = ('status', 'category', 'difficulty', 'upload_date')
    search_fields = ('title', 'description', 'extracted_text')
    prepopulated_fields = {'slug': ('title',)}
