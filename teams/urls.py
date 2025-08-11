from django.urls import path
from .views import *


urlpatterns=[
    path('teams/', TeamView.as_view() , name = 'teams'),
    path('team/<int:id>/', ManageTeam.as_view(), name = 'manage_teams')

]