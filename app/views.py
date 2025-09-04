from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Movie, Actor, CommitMovie
from .serializers import MovieSerializer, ActorSerializer, CommitMovieSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

# ---------------------------
# CommitMovie CRUD
# ---------------------------
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def commit_list_create(request):
    if request.method == 'GET':
        commits = CommitMovie.objects.filter(author=request.user)
        serializer = CommitMovieSerializer(commits, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = CommitMovieSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(author=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def commit_update_delete(request, pk):
    commit = get_object_or_404(CommitMovie, pk=pk, author=request.user)

    if request.method == 'PUT':
        serializer = CommitMovieSerializer(commit, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        commit.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------------------------
# Movie va Actor GET
# ---------------------------
@api_view(['GET'])
def movie_list(request):
    movies = Movie.objects.all()
    serializer = MovieSerializer(movies, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def actor_list(request):
    actors = Actor.objects.all()
    serializer = ActorSerializer(actors, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# Create your views here.
