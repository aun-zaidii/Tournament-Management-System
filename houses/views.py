from rest_framework.response import Response
from EMS.serializers import HousesSerializer 
from .models import *
from rest_framework.views import APIView
from rest_framework import status
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage








class HouseView(APIView):
    def post(self, request):
        try:
            serializer = HousesSerializer(data = request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'Houses created successfully'}, status = status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

    def get(self,request):
        try:
            houses = Houses.objects.all().order_by('-created_at')
            serializer = HousesSerializer(houses, many=True)
            return Response({'houses': serializer.data}, status = status.HTTP_200_OK)
        except Exception as e:
            return Response ({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    





class ManageHouse(APIView):
    def get(self,request, id):
        try:
            house = Houses.objects.get(id = id)
            serializer = HousesSerializer(house)
            return Response ({'house': serializer.data},status=status.HTTP_200_OK)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response ({'failed':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put (self , request , id):
        try:
            obj = Houses.objects.get(id = id)
            serializer = HousesSerializer(instance = obj, data=request.data)
            serializer.is_valid()
            serializer.save()
            return Response({'success': 'House Updated'}, status = status.HTTP_204_NO_CONTENT)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def delete(self, request, id):
        try:
            obj = Houses.objects.get(id = id)
            obj.delete()
            return Response ({'House deleted successfully'}, status = status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({'failed' : str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        




class PaginatedHouses(APIView):
    def post(self, request):
        try:
            data = request.data
            tournament_name = data.get('tournament_name')
            name = data.get('name')
            wins = data.get('wins')
            losses = data.get('losses')
            created_at = data.get('created_at')
            page_no = data.get('page_no')
            houses = Houses.objects.select_related('tournament').all() 
            if tournament_name:
                houses = houses.filter(tournament__name__icontains=tournament_name)
            if name:
                houses = houses.filter(name__icontains=name)
            if wins:
                houses = houses.filter(wins=wins)
            if losses:
                houses = houses.filter(losses=losses)
            if created_at:
                houses = houses.filter(created_at=created_at)
            p = Paginator(houses,5)
            try:
                page_obj = p.get_page(page_no)
            except PageNotAnInteger:
                page_obj = p.get_page(1)
            except EmptyPage:
                page_obj = p.get_page(p.num_pages)
            serializer = HousesSerializer(houses, many=True)
            return Response({'houses': serializer.data}, status = status.HTTP_200_OK)
        except ValidationError as e:
            return Response({'failed':str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response ({'failed': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
