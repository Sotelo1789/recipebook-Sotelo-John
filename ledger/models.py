"""Models for the Recipe Book app."""

from django.db import models
from django.urls import reverse


class Ingredient(models.Model):
    """Model representing an ingredient."""

    name = models.CharField(max_length=100)

    def __str__(self):
        """Return the name of the ingredient."""
        return self.name

    def get_absolute_url(self):
        """Return the URL to access a detail record for this ingredient."""
        return reverse('ingredient_detail', args=[str(self.id)])


class Recipe(models.Model):
    """Model representing a recipe."""

    name = models.CharField(max_length=100)

    def __str__(self):
        """Return the name of the recipe."""
        return self.name

    def get_absolute_url(self):
        """Return the URL to access a detail record for this recipe."""
        return reverse('recipe_detail', args=[str(self.id)])


class RecipeIngredient(models.Model):
    """
    Model representing the association between a Recipe and an Ingredient,
    including the quantity of the ingredient required for the recipe.
    """
    recipe = models.ForeignKey(
        Recipe, related_name='ingredients', on_delete=models.CASCADE
    )
    ingredient = models.ForeignKey(
        Ingredient, related_name='recipe', on_delete=models.CASCADE
    )
    quantity = models.CharField(max_length=50)

    def __str__(self):
        """Return a string representation of the recipe ingredient."""
        return f"{self.ingredient.name} ({self.quantity})"
