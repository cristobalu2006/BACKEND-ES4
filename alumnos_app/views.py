from rest_framework.authtoken.models import Token

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate


from alumnos_app.models import alumno, asignatura_semestre
from alumnos_app.serializers import AlumnoSerializer, AsignaturaSerializer

#LOGIN Y LOGOUT___________________________________
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):

    usuario  = request.data.get('username')
    password = request.data.get('password')

    if not usuario or not password:
        return Response(
            {'error': 'Se requieren usuario y contraseña'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = authenticate(username=usuario, password = password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)

        return Response ({
                'token':token.key,
                'usuario': user.username,
                'user_id': user.id}, status=status.HTTP_200_OK)
    else:
        return Response(
            {'error': 'Credenciales no válidas'},
            status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({
        "message": "Usuario ha cerrado la sesión correctamente"
    }, status=status.HTTP_202_ACCEPTED)



#ALUMNO___________________________________
@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_alumno(request):
    pass


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_alumnos(request):
    pass

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def asignaturas_de_alumno(request):
    pass


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_alumno(request):
    pass

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_alumno(request):
    pass


#ASIGNATURAS___________________________________


@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_asignatura(request):
    pass


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_asignaturas(request):
    pass

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_asignatura(request):
    pass

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_asignatura(request):
    pass
