from django.contrib import admin
from .models import Category
# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields={'slug':('category_name',)}
    list_display=['category_name','slug','description','cat_image','is_active','created_at']
    list_filter=['category_name']
    search_fields=['category_name','slug','description']
    