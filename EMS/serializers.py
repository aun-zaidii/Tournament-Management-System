from rest_framework import serializers
from tournaments.models import *
from knights.models import *
from matches.models import *
from events.models import *
from houses.models import *
from teams.models import *





class TournamentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tournaments
        fields = '__all__' 



class KnightsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Knights
        fields = '__all__' 


    

class EventsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Events
        fields = '__all__' 





class MatchesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Matches
        fields = '__all__' 




class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registrations
        fields = '__all__'




class HousesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Houses
        fields = '__all__'




class TeamsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teams
        fields = '__all__'




class ResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = Matches
        fields = ['knight1','knight2','team1','team2','winner_knight', 'winner_team', 'score', 'notes']






class MatchBracketSerializer(serializers.ModelSerializer):
    class Meta:
        model = MatchBrackets
        fields = '__all__'