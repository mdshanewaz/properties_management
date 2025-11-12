from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from property_app.models import PropertyModel
from property_app.serializers import PropertySerializer

# Create your views here.
@api_view(['POST'])
@permission_classes((IsAuthenticated,))
def create_property_view(request):
   
    serializer = PropertySerializer(data=request.data)

    if serializer.is_valid():
        division = serializer.validated_data.get('division')
        district = serializer.validated_data.get('district')
        
        # Check if the district belongs to the selected division
        if district.division != division:
            return Response({"error": "Selected district does not belong to the selected division."}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer.save(user=request.user)
        return Response({'message' : 'Property is created successfully', 'data':serializer.data}, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)