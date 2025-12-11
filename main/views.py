from django.shortcuts import render
from rest_framework import status as error
from rest_framework.decorators import APIView
from django.shortcuts import get_object_or_404
from rest_framework.response import Response

from .models import Movie,Category
from .serializer import MovieSerializer,CategorySerializer
# Create your views here.

class MovieCreateGet(APIView):
    def get(self,request):
        movie = Movie.objects.all()
        serializer = MovieSerializer(movie,many = True)
        return Response(serializer.data)
    def post(self,request):
        movie = Movie.objects.all()
        serializer = MovieSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':"Your Movie Succesfully added to us!!! :)",
                             'data':serializer.data},status=error.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors)
class MovieUpdateDetailDelete(APIView):
    def put(self,request,pk):
        movie = get_object_or_404(Movie,pk=pk)
        serializer = MovieSerializer(movie,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':"Your Movie Succesfully updateded to us!!! :)",
                             'data':serializer.data},status=error.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors)
    def patch(self,request,pk):
        movie = get_object_or_404(Movie,pk=pk)
        serializer = MovieSerializer(movie,data = request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':"Your Movie Succesfully updateded to us!!! :)",
                             'data':serializer.data},status=error.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors)
    def delete(self,request,pk):
        movie = get_object_or_404(Movie,pk=pk)
        movie.delete()
        return Response({'message':"Your Movie Succesfully deleted from us!!! :("},status=error.HTTP_202_ACCEPTED)