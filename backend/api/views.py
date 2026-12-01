from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

@api_view(['GET'])
@authentication_classes([])
@permission_classes([AllowAny])
def publico(request):
    return Response({'mensaje': 'acceso publico'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def privado(request):
    return Response({'mensaje': 'acceso privado', 'usuario': request.user.get_username()})
