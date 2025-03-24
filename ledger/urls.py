from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('recipes/list', views.recipes_list, name='recipes_list'),
    path('recipe/<int:pk>', views.recipe_detail, name='recipe_detail'),
    path('login/', auth_views.LoginView.as_view(
        template_name='ledger/login.html'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('recipe/add', views.RecipeCreateView.as_view(), name='recipe_add'),
    path('recipe/<int:pk>/add_image', views.RecipeImageCreateView.as_view(), name='recipe_image_add'),
]
