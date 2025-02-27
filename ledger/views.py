"""Views for the Recipe Book app."""

from django.shortcuts import render, get_object_or_404
from .models import Recipe


def recipes_list(request):
    """
    View to list all recipes.
    
    Retrieves all Recipe objects from the database and passes them to the
    'ledger/recipes_list.html' template.
    """
    recipes = Recipe.objects.all()
    context = {'recipes': recipes}
    return render(request, 'ledger/recipes_list.html', context)


def recipe_detail(request, pk):
    """
    View to display the detail of a specific recipe.
    
    Retrieves the Recipe object by primary key (pk) or returns a 404 error if not found.
    """
    recipe = get_object_or_404(Recipe, pk=pk)
    context = {'recipe': recipe}
    return render(request, 'ledger/recipe_detail.html', context)
