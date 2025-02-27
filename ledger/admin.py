from django.contrib import admin
from .models import Ingredient, Recipe, RecipeIngredient

class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient
    extra = 1  # Number of extra forms to display

class RecipeAdmin(admin.ModelAdmin):
    inlines = [RecipeIngredientInline]

admin.site.register(Ingredient)
admin.site.register(Recipe, RecipeAdmin)
# Optionally, if you want RecipeIngredient to show separately, register it:
# admin.site.register(RecipeIngredient)
