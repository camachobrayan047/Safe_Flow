from django.db import models

# Create your models here.

class AsambleaCopropietarios(models.Model):
    id_asamblea = models.AutoField(primary_key=True)
    numero_acta = models.CharField(max_length=20)
    fecha_reunion = models.DateField()
    art_referencia = models.CharField(max_length=30)
    des_acuerdo = models.TextField()

class Tarifa(models.Model):
    id_tarifa = models.AutoField(primary_key=True)
    tipo_vehiculo = models.CharField(max_length=20)
    valor_minuto = models.DecimalField(max_digits=10, decimal_places=2) # MONEY
    id_asamblea = models.ForeignKey(AsambleaCopropietarios, on_delete=models.PROTECT)

class Vehiculos(models.Model):
    placa = models.CharField(max_length=10, primary_key=True)
    numero_chasis = models.CharField(max_length=30, unique=True)
    tipo = models.CharField(max_length=20)
    linea = models.CharField(max_length=50)
    modelo = models.IntegerField()
    cilindraje = models.IntegerField()
    color = models.CharField(max_length=20)
    servicio = models.CharField(max_length=20)
    clase_vehiculo = models.CharField(max_length=20)


class Registro_Acceso(models.Model):
    id_registro = models.AutoField(primary_key=True)
    placa = models.ForeignKey(Vehiculos, on_delete=models.RESTRICT, db_column='placa')
    fecha_entrada = models.DateField()
    hora_entrada = models.TimeField()
    fecha_salida = models.DateField(null=True, blank=True)
    hora_salida = models.TimeField(null=True, blank=True)

class Pago(models.Model):
    id_pago = models.AutoField(primary_key=True)
    metodo_pago = models.CharField(max_length=20)
    fecha_caja = models.DateField()
    hora_caja = models.TimeField()
    id_registro = models.OneToOneField(Registro_Acceso, on_delete=models.PROTECT, unique=True)

class Recaudo(models.Model):
    numero_factura = models.AutoField(primary_key=True)
    id_pago = models.OneToOneField(Pago, on_delete=models.PROTECT, unique=True)
    id_tarifa = models.ForeignKey(Tarifa, on_delete=models.PROTECT)
    id_confirmacion = models.CharField(max_length=50, unique=True)
    sub_total = models.DecimalField(max_digits=10, decimal_places=2) 