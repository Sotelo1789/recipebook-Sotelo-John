"""Models for the Recipe Book app."""

from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Profile(models.Model):
    """
    Extends the default User model with additional information.
    Name is at most 50 characters.
    Short bio is stored as a TextField.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    short_bio = models.TextField()

    def __str__(self):
        """Return the profile name."""
        return self.name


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
    author = models.ForeignKey(
        User, related_name='recipes', on_delete=models.CASCADE
    )
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        """Return the name of the recipe."""
        return self.name

    def get_absolute_url(self):
        """Return the URL to access a detail record for this recipe."""
        return reverse('recipe_detail', args=[str(self.id)])


class RecipeIngredient(models.Model):
    """
    Model representing the association between a Recipe and an Ingredient,
    including the quantity required.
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


class RecipeImage(models.Model):
    """
    Model representing an image for a recipe.
    The image field is required. The description is limited to 255 characters.
    """
    image = models.ImageField(upload_to='recipe_images/')
    description = models.CharField(max_length=255)
    recipe = models.ForeignKey(
        Recipe, related_name='images', on_delete=models.CASCADE
    )

    def __str__(self):
        """Return the description of the recipe image."""
        return self.description
