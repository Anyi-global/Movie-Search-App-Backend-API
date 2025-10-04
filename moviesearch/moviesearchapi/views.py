from django.shortcuts import render
from django.conf import settings
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import MovieSerializer

# Create your views here.
# class-based API view
class MovieSearchAPIView(APIView):
    def get(self, request):
        title = request.query_params.get('title')
        if not title:
            return Response({"error: Please enter a movie title"}, status=400)
        
        api_key = settings.OMDB_API_KEY
        url = f'http://www.omdbapi.com/'

        params = {
            't': title,
            'apikey': api_key
        }

        response = requests.get(url, params=params)
        print(response)  # for debugging purposes

        data = response.json()
        print(data)  # for debugging purposes

        # retrieve only relevant data as specified in the serializer
        movie_data = {
            'title': data.get('Title'),
            'year': data.get('Year'),
            'plot': data.get('Plot'),
            'released': data.get('Released'),
            'director': data.get('Director'),
            'writer': data.get('Writer'),
            'actors': data.get('Actors'),
            'language': data.get('Language'),
            'country': data.get('Country'),
        }

        if data.get('Response') == 'False':
            return Response({"error": data.get('Error')}, status=404)
        
        # convert to JSON and return the response
        serializer = MovieSerializer(movie_data)
        print(serializer.data)  # for debugging purposes
        return Response(serializer.data, status=200)