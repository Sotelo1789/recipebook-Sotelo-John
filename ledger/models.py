from django.db import models
from django.urls import reverse

# Create your models here.
class Ingredient(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        # Assuming you might create a detail view for Ingredient later.
        return reverse('ingredient_detail', args=[str(self.id)])

class Recipe(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        # This URL is used to link to the detail page for a Recipe.
        return reverse('recipe_detail', args=[str(self.id)])

class RecipeIngredient(models.Model):
    # Recipe's foreign key gets a related_name of "ingredients"
    recipe = models.ForeignKey(Recipe, related_name='ingredients', on_delete=models.CASCADE)
    # Ingredient's foreign key gets a related_name of "recipe"
    ingredient = models.ForeignKey(Ingredient, related_name='recipe', on_delete=models.CASCADE)
    quantity = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.ingredient.name} ({self.quantity})"