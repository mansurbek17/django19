from django.urls import path
from .views import *

urlpatterns = [
    path('commits/', commit_list_create, name='commit-list-create'),
    path('commits/<int:pk>/', commit_update_delete, name='commit-update-delete'),
    path('movies/', movie_list, name='movie-list'),
    path('actors/', actor_list, name='actor-list'),
]
