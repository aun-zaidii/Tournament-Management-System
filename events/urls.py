from django.urls import path
from .views import *


urlpatterns=[
    path('events/<int:id>/', EventView.as_view() , name = 'events'),
    path('event/<int:id>/', ManageEvent.as_view() , name = 'manage_event'),
    path('events/paginated', PaginatedEvents.as_view() , name = 'paginated_events')
]