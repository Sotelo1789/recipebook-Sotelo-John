"""Views for the Recipe Book app."""

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView
from django.urls import reverse, reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Recipe, RecipeImage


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


class RecipeCreateView(LoginRequiredMixin, CreateView):
    """
    View to create a new recipe.
    Automatically sets the logged-in user as the author.
    """
    model = Recipe
    fields = ['name']
    template_name = 'ledger/recipe_add.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('recipe_detail', kwargs={'pk': self.object.pk})


class RecipeImageCreateView(LoginRequiredMixin, CreateView):
    """
    View to upload a new image for a recipe.
    Sets the recipe for the image using the URL parameter.
    """
    model = RecipeImage
    fields = ['image', 'description']
    template_name = 'ledger/recipe_image_add.html'

    def form_valid(self, form):
        recipe = get_object_or_404(Recipe, pk=self.kwargs['pk'])
        form.instance.recipe = recipe
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('recipe_detail', kwargs={'pk': self.kwargs['pk']})
