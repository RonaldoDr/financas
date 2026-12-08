from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import MetaEconomia
from .serializers import MetaEconomiaSerializer


@api_view(["GET", "POST"])
def metas_lista(request):
    if request.method == "GET":
        metas = MetaEconomia.objects.all()
        serializer = MetaEconomiaSerializer(metas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    serializer = MetaEconomiaSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
