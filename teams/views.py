from rest_framework.response import Response
from .models import Teams
from EMS.serializers import TeamsSerializer
from events.models import Events
from rest_framework.views import APIView
from rest_framework import status
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage




class TeamView(APIView):
    def post(self, request):
        try:
            data = request.data.copy()    
            event_names  = data.get('events',[])
            events = Events.objects.filter(type__in = event_names)
            data['events'] =  [event.id for event in events]
            serializer = TeamsSerializer(data=data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'Team created successfully'}, status = status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



    def get(self, request):
        try:
            teams = Teams.objects.all().order_by('-created_at')
            serializer = TeamsSerializer(teams, many=True)
            return Response({'teams': serializer.data}, status = status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        







class ManageTeam(APIView):
    def get(self,request, id):
        try:
            team = Teams.objects.get(id = id)
            serializer = TeamsSerializer(team)
            return Response ({'team': serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def put(self, request, id):
        try:
            obj = Teams.objects.get(id = id)
            serializer = TeamsSerializer(instance = obj, data=request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success' : 'team updated'}, status=status.HTTP_204_NO_CONTENT)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def delete(self, request, id):
        try:
            obj = Teams.objects.get(id = id)
            obj.delete()
            return Response ({'success':'Team deleted'}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        




class PaginatedTeams(APIView):
    def post(self, request):
        try:
            data = request.data
            name = data.get('name')
            house_name = data.get('house_name')
            event_name = data.get('event_name')
            speciality = data.get('speciality')
            wins = data.get('wins')
            losses = data.get('losses')
            created_at = data.get('created_at')
            page_no = data.get('page_no')

            teams = Teams.objects.select_related('house').prefetch_related('events').all()

            if name:
                teams = teams.filter(name__icontains=name)
            if house_name:
                teams = teams.filter(house__name__icontains=house_name)
            if event_name:
                teams = teams.filter(events__name__icontains=event_name)
            if speciality:
                teams = teams.filter(speciality__icontains=speciality)
            if wins:
                teams = teams.all().order_by(wins)
            if losses:
                teams = teams.all().order_by(losses)
            if created_at:
                teams = teams.filter(created_at=created_at)

            p = Paginator(teams,5)
            try:
                page_obj = p.get_page(page_no)
            except PageNotAnInteger:
                page_obj = p.get_page(1)
            except EmptyPage:
                page_obj = p.get_page(p.num_pages)
            serializer = TeamsSerializer(page_obj, many=True)
            return Response({'teams': serializer.data})
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR) 
