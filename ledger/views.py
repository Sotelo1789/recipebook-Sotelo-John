"""Views for the Recipe Book app."""


from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import views as auth_views
from .models import Recipe


def recipes_list(request):
    """
    View to list all recipes.
    Retrieves all Recipe objects from the database and passes them to the template.
    """
    recipes = Recipe.objects.all()
    context = {'recipes': recipes}
    return render(request, 'ledger/recipes_list.html', context)


@login_required
def recipe_detail(request, pk):
    """
    View to display the detail of a specific recipe.
    Accessible only to logged-in users.
    """
    recipe = get_object_or_404(Recipe, pk=pk)
    context = {'recipe': recipe}
    return render(request, 'ledger/recipe_detail.html', context)

