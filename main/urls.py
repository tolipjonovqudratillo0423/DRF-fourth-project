from django.urls import path

from .views import MovieCreateGet,MovieUpdateDetailDelete
urlpatterns = [
    path('<int:pk>/',MovieUpdateDetailDelete.as_view()),
    path('',MovieCreateGet.as_view()),
]