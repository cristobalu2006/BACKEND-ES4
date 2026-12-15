from rest_framework import serializers

from alumnos_app.models import alumno
from alumnos_app.models import asignatura_semestre


class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = alumno
        fields = '__all__'

class AsignaturasSerializer(serializers.ModelSerializer):
    class Meta:
        model = asignatura_semestre
        fields = '__all__'