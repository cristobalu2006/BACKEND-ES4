from rest_framework.authtoken.models import Token

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.throttling import AnonRateThrottle
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate


from alumnos_app.models import alumno, asignatura_semestre
from alumnos_app.serializers import AlumnoSerializer, AsignaturaSerializer



#LOGIN Y LOGOUT___________________________________
@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([AnonRateThrottle])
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
    alumno_deserializado = AlumnoSerializer(data=request.data)

    if alumno_deserializado.is_valid():
        alumno_deserializado.save()

        return Response(alumno_deserializado.data, status=status.HTTP_201_CREATED)

    return Response(alumno_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_alumnos(request):
    try:
        listado_alumnos = alumno.objects.all()
        serializado = AlumnoSerializer(listado_alumnos, many=True)

        return Response(serializado.data, status=status.HTTP_200_OK)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def asignaturas_de_alumno(request, id):
    try:
        alumnoObtenido = alumno.objects.get(id=id)

        asignaturas_alumno = asignatura_semestre.objects.filter(alumno_id=id)
        serializado = AsignaturaSerializer(asignaturas_alumno, many=True)

        return Response(serializado.data, status=status.HTTP_200_OK)
    except alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_alumno(request, id):
    try:
        alumno_obtenido = alumno.objects.get(id=id)
        serializado = AlumnoSerializer(alumno_obtenido, data=request.data, partial=True)

        if serializado.is_valid():
            serializado.save()
            return Response(serializado.data, status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_400_BAD_REQUEST)

    except alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_alumno(request, id):
    try:
        alumno_obtenido = alumno.objects.get(id=id)
        alumno_obtenido.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)

#ASIGNATURAS___________________________________


@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_asignatura(request):
    asignaturas_deserializado = AsignaturaSerializer(data=request.data)

    if asignaturas_deserializado.is_valid():
        asignaturas_deserializado.save()

        return Response(asignaturas_deserializado.data, status=status.HTTP_201_CREATED)
    
    return Response(asignaturas_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_asignaturas(request):
    try:
        listado_asignaturas = asignatura_semestre.objects.all()
        serializado = AsignaturaSerializer(listado_asignaturas, many=True)

        return Response(serializado.data, status=status.HTTP_200_OK)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_asignatura(request, id):
    try:
        asignatura_obtenida = asignatura_semestre.objects.get(id=id)
        serializado = AsignaturaSerializer(asignatura_obtenida, data=request.data, partial=True)

        if serializado.is_valid():
            serializado.save()
            return Response(serializado.data, status=status.HTTP_202_ACCEPTED)
        
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    except asignatura_semestre.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_asignatura(request, id):
    try:
        asignatura_obtenida = asignatura_semestre.objects.get(id=id)
        asignatura_obtenida.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    except asignatura_semestre.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)
