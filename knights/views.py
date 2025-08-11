from .models import *
from rest_framework.response import Response
from EMS.serializers import *
from EMS.knight_score import calculate_score
from teams.models import Teams
from rest_framework import status
from rest_framework.views import APIView
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.core.exceptions import ValidationError






class KnightView(APIView):
    def post(self,request):
        try:
            data = request.data.copy()
            data['score'] = calculate_score(data)
            serializer = KnightsSerializer(data=data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'Knight created successfully'},status=status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response ({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

    def get(self):
        try:
            knights = Knights.objects.all().order_by('-created_at')
            serializer = KnightsSerializer(knights, many=True)
            return Response({'knights': serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)





class ManageKnights(APIView):
    def get(self,request, id):
        try:
            knight = Knights.objects.get(id = id)
            serializer = KnightsSerializer(knight)
            return Response ({'knight': serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put (self,request , id):
        try:
            obj = Knights.objects.get(id = id)
            serializer = KnightsSerializer(instance = obj, data=request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success':'Knight Updated'},status=status.HTTP_204_NO_CONTENT)
        except ValidationError as e:
            return Response ({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def delete (request, id):
    try:
        knight = Knights.objects.get(id = id)
        knight.delete()
        return Response({'success':'knight deleted'},status=status.HTTP_204_NO_CONTENT)
    except Exception as e:
        return Response({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)





class KnightRegisteration(APIView):
    def post (self, request,id):
        try:
            data=request.data.copy()
            event_names  = data.get('events',[])
            events = Events.objects.filter(type__in = event_names)
            tournament = Tournaments.objects.get(id=id)
            registered_nights = list(Registrations.objects.values_list('knight',flat= True))
            if  tournament.maxParticipants > len(registered_nights) and data['knight'] not in registered_nights and tournament.status == 'registration_open':
                data['tournament'] = id
                data['events'] =  [event.id for event in events]
                serializer = RegistrationSerializer(data=data)
                serializer.save()
                return Response({'success': 'Knight registered successfully'},status=status.HTTP_201_CREATED)
            else:
                return Response({'failed': 'Knight can not be registered'})
        except ValidationError as e:
            return Response ({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)    
        except Exception as e:
            return Response({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

    def get (self, request,id):
        try:
            registration = Registrations.objects.all(tournament = id)
            serializer = RegistrationSerializer(registration, many = True)
            return Response({'registrations' : serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


                   
            



class AddToTeam(APIView):
    def post(self, request, id):
        try:
            team = Teams.objects.get(id = id)
            data = request.data.copy()
            players = data['players']
            player_not_exist = []
            for player in players:
                obj = Knights.objects.filter(name = player).first()
                if obj:
                    obj.team = team
                    obj.save()
                else:
                    player_not_exist.append(obj.name)
            if player_not_exist:
                return Response(f"These players not exists : {player_not_exist}")
            else:
                return Response({'success':'Players added'},status=status.HTTP_204_NO_CONTENT)
        except ValidationError as e:
            return Response ({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

    def get(self,request, id):
        try:
            team_players = Knights.objects.filter(team = id)
            serializer = KnightsSerializer(team_players, many= True)
            return Response({"players":serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
                   






class PaginatedKnights(APIView):
    def post(self, request):
        try:
            data = request.data
            name = data.get('name')
            team_name = data.get('team_name')
            region = data.get('region')
            speciality = data.get('speciality')
            experience = data.get('experience')
            horse = data.get('horse')
            armor = data.get('armor')
            weapon = data.get('weapon')
            wins = data.get('wins')
            losses = data.get('losses')
            score = data.get('score')
            page_no = data.get('page_no')
            created_at = data.get('created_at')

            
            knights = Knights.objects.select_related('team').all()

            
            if name:
                knights = knights.filter(name__icontains=name)

            if team_name:
                knights = knights.filter(team__name__icontains=team_name)

            if region:
                knights = knights.filter(region__icontains=region)

            if speciality:
                knights = knights.filter(speciality__icontains=speciality)

            if experience:
                knights = knights.filter(experience__icontains=experience)

            if horse:
                knights = knights.filter(horse__icontains =horse )
            
            if armor:
                knights = knights.filter(armor__icontains =armor )
            
            if weapon:
                knights = knights.filter(weapon__icontains =weapon)

            if wins:
                knights = knights.all().order_by('wins')

            if losses:
                knights = knights.all().order_by('-losses')

            if score:
                knights = knights.all().order_by('score')

            if created_at:
                knights = knights.all().order_by('created_at')

            p = Paginator(knights,5)
            try:
                page_obj = p.get_page(page_no)
            except PageNotAnInteger:
                page_obj = p.get_page(1)
            except EmptyPage:
                page_obj = p.get_page(p.num_pages)

            serializer = KnightsSerializer(page_obj, many=True)
            return Response({'knights': serializer.data},status = status.HTTP_200_OK)
        except ValidationError as e:
            return Response ({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response ({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)





