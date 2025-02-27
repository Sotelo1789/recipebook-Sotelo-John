"""Admin configuration for the Recipe Book app."""

from django.contrib import admin
from .models import Ingredient, Recipe, RecipeIngredient


class RecipeIngredientInline(admin.TabularInline):
    """Inline admin descriptor for RecipeIngredient model."""
    model = RecipeIngredient
    extra = 1  # Number of extra forms to display


class RecipeAdmin(admin.ModelAdmin):
    """Admin model for Recipe."""
    inlines = [RecipeIngredientInline]


admin.site.register(Ingredient)
admin.site.register(Recipe, RecipeAdmin)

