from django.urls import path
from .views import *


urlpatterns=[
    path('matches/<int:id>/', MatchView.as_view() , name = 'match'),
    path('match/<int:id>/', ManageMatch.as_view(), name = 'manage_matches'),
    path('match/<int:id>/result/', MatchResult.as_view(), name = 'match_result'),
    path('matches/<int:id>/brackets/', MatchBracketView.as_view(), name = 'match_bracket'),
    path('matches/paginated/', PaginatedMatches.as_view() , name = 'paginated_match'),
]
