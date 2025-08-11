from .models import Tournaments
from EMS.serializers import TournamentsSerializer
from rest_framework.response import Response
from EMS.services import TournamentService
from rest_framework.views import APIView
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from rest_framework import status
from django.core.exceptions import ValidationError

        




class TournamentView(APIView):
    def post(self,request):
        try:
            serializer = TournamentsSerializer(data=request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'Tournament created successfully'}, status = status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response({'failed': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

    def get (self,request):
        try:
            tournaments = Tournaments.objects.all().order_by('-created_at')
            serializer = TournamentsSerializer(tournaments, many=True)
            return Response({'tournaments': serializer.data}, status = status.HTTP_200_OK )
        except Exception as e:
            return Response ({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

class ManageTournament (APIView):
    def get(self,request, id):
        try:
            tournament = Tournaments.objects.get(id = id)
            serializer = TournamentsSerializer(tournament)
            return Response ({'tournament': serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put (self, request , id):
        try:
            obj = Tournaments.objects.get(id = id)
            serializer = TournamentsSerializer(instance = obj, data = request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success' : 'Tournament Updated'}, status = status.HTTP_204_NO_CONTENT )
        except ValidationError as e:
            return Response({'failed': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def delete(self, request, id):
        try:
            obj = Tournaments.objects.get(id = id)
            obj.delete()
            return Response ({'Tournament deleted successfully'}, status = status.HTTP_204_NO_CONTENT )
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        





class StartTournament(APIView): 
    def put(self,request, id):
        try:
            service = TournamentService
            result = service.start(id)
            return Response(result)
        except ValidationError as e:
            return Response({'fsiled':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    


class PaginatedTournament (APIView):
    def post (self,request):
        try:
            data = request.data
            name = data.get('name')
            location = data.get('location')
            status = data.get('status')
            startDate = data.get('startDate')
            endDate = data.get('endDate')
            created_at = data.get('created_at')
            page_no = data.get('page_no')

            tournaments = Tournaments.objects.all()
            if name:
                tournaments = tournaments.filter(name__icontains=name)

            if location:
                tournaments = tournaments.objects.filter(location=location)

            if status:
                tournaments = tournaments.objects.filter(status__icontains=status)

            if startDate:
                tournaments = tournaments.objects.all().order_by(startDate)

            if endDate:
                tournaments = tournaments.objects.all().order_by(endDate)

            if created_at:
                tournaments = tournaments.objects.all().order_by('created_at')

            p = Paginator(tournaments,10)
            try:
                page_obj = p.get_page(page_no)
            except PageNotAnInteger:
                page_obj = p.get_page(1)
            except EmptyPage:
                page_obj = p.get_page(p.num_pages)
            serializer = TournamentsSerializer(page_obj, many=True)
            return Response({'tournaments': serializer.data}, status = status.HTTP_200_OK )
        except ValidationError as e:
            return Response({'failed': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)