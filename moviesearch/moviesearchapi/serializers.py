from rest_framework import serializers

# Serializer for movie data
class MovieSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=100)
    year = serializers.CharField(max_length=4)
    plot = serializers.CharField()
    released = serializers.CharField(max_length=20)
    director = serializers.CharField(max_length=100)
    writer = serializers.CharField(max_length=100)
    actors = serializers.CharField(max_length=200)
    language = serializers.CharField(max_length=50)
    country = serializers.CharField(max_length=50)