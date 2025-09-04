from rest_framework import serializers
from .models import Movie, Actor, CommitMovie

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'name', 'birthdate']

class MovieSerializer(serializers.ModelSerializer):
    actor = ActorSerializer(many=True, read_only=True)
    class Meta:
        model = Movie
        fields = ['id', 'name', 'year', 'photo', 'genre', 'actor']

class CommitMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommitMovie
        fields = ['id', 'title', 'movie', 'create_ed', 'update_ed']
