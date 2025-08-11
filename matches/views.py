from .models import Matches,MatchBrackets,MatchParticipant
from events.models import *
from EMS.serializers import MatchesSerializer,ResultSerializer,MatchBracketSerializer
from rest_framework.response import Response 
from rest_framework.views import APIView
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.db.models import Prefetch
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.prefetch import GenericPrefetch
from teams.models import Teams
from knights.models import Knights
from django.db.models import Prefetch
from rest_framework import status
from django.core.exceptions import ValidationError








class MatchView(APIView):
    def post(self, request, id):
        data = request.data.copy()
        try:
            Events.objects.filter(id = id)
            data['event'] = id
            serializer = MatchesSerializer(data = data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'Match Scheduled successfully'}, status=status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response ({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        


    def get(self, request, id):
         try:
            objs = Matches.objects.filter(event_id = id).order_by('scheduledTime')
            serializer = MatchesSerializer(objs, many = True)
            return Response({'matches': serializer.data}, status=status.HTTP_200_OK)
         except Exception as e:
             return Response({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
         



class ManageMatch(APIView):
    def get(self,request, id):
        try:
            match = Matches.objects.get(id = id)
            serializer = MatchesSerializer(match)
            return Response ({'match': serializer.data},status=status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put (self , request , id):
        try:
            obj = Matches.objects.get(id = id)
            serializer = MatchesSerializer(instance = obj, data=request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'Match Updated'}, status = status.HTTP_204_NO_CONTENT)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def delete(self, request, id):
        try:
            obj = Matches.objects.get(id = id)
            obj.delete()
            return Response ({'Match deleted successfully'}, status = status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class MatchResult(APIView):
    def get(self, request,id):
        try:
            match =  Matches.objects.get(id = id)
            result = ResultSerializer(match, many = True)
            return Response({'Result':result.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed': str(e)})
    
class MatchBracketView(APIView):
    def get(self,request,id):
        try:
            bracket = MatchBrackets.objects.filter(event = id )
            serializer = MatchBracketSerializer(bracket, many = True)
            return Response({'Brackets':serializer.data}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PaginatedMatches(APIView):
    def post(self, request):
        try:
            data = request.data
            event_name = data.get('event_name')
            participant1_name = data.get('participant1_name')
            participant2_name = data.get('participant2_name')
            winner_name = data.get('winner_name')
            scheduled = data.get('scheduled')
            completed = data.get('completed')
            page_no = data.get('page_no')
            # participent = MatchParticipant.objects.prefetch_related(
            #     GenericPrefetch(
            #         "content_object",
            #     {
                    
            #         ContentType.objects.get_for_model(Teams): Prefetch('team_set', queryset=Teams.objects.all()),
            #         ContentType.objects.get_for_model(Knights): Prefetch('knight_set', queryset=Knights.objects.all()),
            #     }
            # )
            # ,'event').all()
            # matches = Matches.objects.prefetch_related(participent).all()

            matches = Matches.objects.prefetch_related('event',
                Prefetch(
                    queryset=MatchParticipant.objects.prefetch_related(
                        GenericPrefetch(
                            'content_object',
                            {
                                Teams: Teams.objects.all(),
                                Knights: Knights.objects.all()
                            }
                        )
                    )
                )
            )


            if event_name:
                matches = matches.filter(event__name__icontains=event_name)

            if participant1_name:
                matches = matches.filter(queryset__name__icontains=participant1_name)

            if participant2_name:
                matches = matches.filter(participant__name__icontains=participant2_name)

            if winner_name:
                matches = matches.filter(winner__name__icontains=winner_name)

            if scheduled:
                matches = matches.filter(scheduledTime=scheduled)

            if completed:
                matches = matches.filter(completedat=completed)

            p = Paginator(matches,10)
            try:
                page_obj = p.get_page(page_no)
            except PageNotAnInteger:
                page_obj = p.get_page(1)
            except EmptyPage:
                page_obj = p.get_page(p.num_pages)

            serializer = MatchesSerializer(page_obj, many=True)
            return Response({'matches': serializer.data})
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e :
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)








