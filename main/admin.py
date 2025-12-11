from django.contrib import admin

from .models import Movie,Category

# Register your models here.
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title','slug','duration','is_active']
    list_editable = ['is_active']
    prepopulated_fields = {'slug':('title',)}
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title','slug','is_active']
    list_editable = ['is_active']
    prepopulated_fields = {'slug':('title',)}
    