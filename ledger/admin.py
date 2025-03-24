"""Admin configuration for the Recipe Book app."""

from django.contrib import admin
from .models import Ingredient, Recipe, RecipeIngredient, RecipeImage


class RecipeIngredientInline(admin.TabularInline):
    """Inline admin descriptor for RecipeIngredient model."""
    model = RecipeIngredient
    extra = 1  # Number of extra forms to display


class RecipeImageInline(admin.TabularInline):
    """Inline admin descriptor for RecipeImage model."""
    model = RecipeImage
    extra = 1


class RecipeAdmin(admin.ModelAdmin):
    """Admin model for Recipe."""
    inlines = [RecipeIngredientInline, RecipeImageInline]


admin.site.register(Ingredient)
admin.site.register(Recipe, RecipeAdmin)
# Optionally, if you want RecipeIngredient or RecipeImage to show separately, register them:
# admin.site.register(RecipeIngredient)
# admin.site.register(RecipeImage)