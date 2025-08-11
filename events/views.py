from .models import *
from EMS.serializers import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage




class EventView(APIView):
    def post(self, request , id):  
        try:
            data=request.data.copy()
            Tournaments.objects.get(id=id)
            data['tournament'] = id
            serializer = EventsSerializer(data=data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'EVENT created successfully'}, status = status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response({'failed': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def get(self, request, id):
        try:
            events = Events.objects.filter(tournament_id=id)
            events.exists()
            serializer = EventsSerializer(events, many=True)
            return Response({'events': serializer.data}, status = status.HTTP_200_OK)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        


class ManageEvent(APIView):
    def get(self,request, id):
        try:
            event = Events.objects.get(id = id)
            serializer = EventsSerializer(event)
            return Response ({'event': serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def put (self , request , id):
        try:
            obj = Events.objects.get(id = id)
            serializer = EventsSerializer(instance = obj, data=request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'Event Updated'}, status = status.HTTP_204_NO_CONTENT)
        except ValidationError as e:
            return Response({'failed': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def delete(self, request, id):
        try:
            obj = Events.objects.get(id = id)
            obj.delete()
            return Response ({'Event deleted successfully'}, status = status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    






class PaginatedEvents(APIView):
    def post(self, request):
        try:
            data = request.data
            tournament_name = data.get('tournament_name')
            name = data.get('name')
            type = data.get('type')
            date = data.get('date')
            maxParticipant = data.get('maxParticipant')
            status = data.get('status')
            page_no = data.get('page_no')
            
            events = Events.objects.select_related('tournament').all()

            
            if tournament_name:
                events = events.filter(tournament__name__icontains=tournament_name)

            if name:
                events = events.filter(name__icontains=name)

            if type:
                events = events.filter(type=type)

            if status:
                events = events.filter(status=status)

            if date:
                events = events.all().order_by(date)

            if maxParticipant:
                events = events.all().order_by(maxParticipant)
            p = Paginator(events,5)
            try:
                page_obj = p.get_page(page_no)
            except PageNotAnInteger:
                page_obj = p.get_page(1)
            except EmptyPage:
                page_obj = p.get_page(p.num_pages)
            serializer = EventsSerializer(events, many=True)
            return Response({'events': serializer.data})
        except ValidationError as e:
            return Response({'failed': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response ({'failed': str}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)