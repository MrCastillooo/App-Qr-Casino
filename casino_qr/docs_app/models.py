from django.db import models

class Documento(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    pdf = models.FileField(upload_to='documentos/') # Se guardará en /media/documentos/
    password = models.CharField(max_length=50) # Contraseña para este PDF

    def __str__(self):
        return self.titulo
    

class Pozo(models.Model):
    n_pozo = models.IntegerField(unique=True, verbose_name="N° Pozo")
    modelo = models.CharField(max_length=50)
    nombre = models.CharField(max_length=200)
    maquinas = models.TextField(verbose_name="Máquinas", blank=True, null=True)
    # Usamos DecimalField para dinero, es más preciso
    base = models.DecimalField(max_digits=15, decimal_places=2)
    tope = models.DecimalField(max_digits=15, decimal_places=2)

    class Meta:
        # Ordenamos los pozos por su número por defecto
        ordering = ['n_pozo']

    def __str__(self):
        return f"{self.n_pozo} - {self.nombre}"