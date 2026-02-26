from django.shortcuts import render, get_object_or_404, redirect
from django.views import View

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework import status

from .models import Meseros
from .serializers import MeserosSerializer


class MeseroListAPIView(APIView):
    """c) Serializer — todos los meseros."""
    def get(self, request):
        meseros    = Meseros.objects.all()
        serializer = MeserosSerializer(meseros, many=True)
        return Response({'meseros': serializer.data})


class MeseroUpdateAPIView(APIView):
    """e) Editar mesero — PROTEGIDO con Token."""
    authentication_classes = [TokenAuthentication]
    permission_classes     = [IsAuthenticated]

    def put(self, request, pk):
        mesero     = get_object_or_404(Meseros, pk=pk)
        serializer = MeserosSerializer(mesero, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Vista HTML
class MeseroListView(View):
    def get(self, request):
        meseros = Meseros.objects.all()
        return render(request, 'meseros/meseros_list.html', {'meseros': meseros})
