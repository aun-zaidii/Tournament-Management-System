from django.urls import path
from .views import *


urlpatterns=[
    path('houses/', HouseView.as_view() , name = 'houses'),
    path('house/<int:id>/', ManageHouse.as_view() , name = 'manage_houses'),
    path('houses/paginated', PaginatedHouses.as_view() , name = 'paginated_houses'),
    
]
