from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class alumno(models.Model):
    rut = models.CharField(unique=True, max_length=12, null=False)
    nombres = models.CharField(max_length=100, null=False)
    apellidos = models.CharField(max_length=100, null=False)
    email = models.EmailField(max_length=100, null=False)
    carrera = models.CharField(max_length=100, null=False)

    class Meta:
        verbose_name_plural = 'alumnos'
        ordering = ['nombres']

    def __str__(self):
        return f'Rut: {self.rut} Nombres: {self.nombres} Apellidos: {self.apellidos} Email: {self.email} Carrera:{self.carrera}'

class asignatura_semestre(models.Model):
    codigo = models.CharField(max_length=10, null=False)
    nombre = models.CharField(max_length=100, null = False)
    semestre = models.CharField(max_length=6, null = False)
    notafinal = models.DecimalField(
        default=2.1,
        max_digits=2,
        decimal_places=1,
        validators=[
            MinValueValidator(Decimal('4.0')),
            MaxValueValidator(Decimal('7.0')),
        ])

    alumno_id = models.ForeignKey(alumno, on_delete=models.CASCADE, null=False)

    class Meta:
        verbose_name_plural = 'asignaturas_semestres'
        ordering = ['codigo']

    def __str__(self):
        return f'Código: {self.codigo} Nombre: {self.nombre} Semestre: {self.semestre} Nota final: {self.notafinal}'