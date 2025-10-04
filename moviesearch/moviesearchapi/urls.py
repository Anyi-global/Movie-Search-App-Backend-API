from django.urls import path
from .views import MovieSearchAPIView

# configure the URL for the API endpoint
urlpatterns = [
    path('search/', MovieSearchAPIView.as_view(), name='movie-search'),
]