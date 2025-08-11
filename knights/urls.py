from django.urls import path
from .views import *


urlpatterns=[
    path('knights/',  KnightView.as_view(), name = 'knight'),
    path('knight/<int:id>/', ManageKnights.as_view(), name='manage_knight'),
    path('knights/paginated/', PaginatedKnights.as_view() , name = 'paginated_knights'),
    path('knight/<int:id>/register/', KnightRegisteration.as_view() , name = 'register'),
    path('knights/team/<int:id>/', AddToTeam.as_view() , name = 'addteam'),

]