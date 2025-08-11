from django.urls import path
from .views import *


urlpatterns=[
    path('tournaments/', TournamentView.as_view() , name = 'tournaments'),
    path('tournament/<int:id>/', ManageTournament.as_view() , name = 'manage_tournaments'),
    path('tournaments/<int:id>/start/', StartTournament.as_view() , name = 'start_tournaments'),
    path('tournaments/paginated/', PaginatedTournament.as_view() , name = 'paginated_tournaments'),
]