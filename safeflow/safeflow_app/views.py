from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Vehiculos
from django.shortcuts import get_object_or_404, redirect

def mostrar_pagina_inicio(request):
    return render(request, 'inicio.html')



def insertar_vehiculo(request):
    if request.method == 'POST':
        v_placa = request.POST.get('placa')
        v_numero_chasis = request.POST.get('numero_chasis')
        
        # 1. Comprobamos si ya existe la placa o el chasis
        vehiculo_existente = Vehiculos.objects.filter(placa=v_placa).exists()
        chasis_existente = Vehiculos.objects.filter(numero_chasis=v_numero_chasis).exists()

        if vehiculo_existente or chasis_existente:
            messages.error(request, "Error: Ya existe un vehículo con esa placa o ese número de chasis.")
        else:
            # 2. Procedemos a insertar si no existe
            v_tipo = request.POST.get('tipo')
            v_linea = request.POST.get('linea')
            v_modelo = request.POST.get('modelo')
            v_cilindraje = request.POST.get('cilindraje')
            v_color = request.POST.get('color')
            v_servicio = request.POST.get('servicio')
            v_clase_vehiculo = request.POST.get('clase_vehiculo')

            if all([v_placa, v_numero_chasis, v_tipo, v_linea, v_modelo, v_cilindraje, v_color, v_servicio, v_clase_vehiculo]):
                Vehiculos.objects.create(
                    placa=v_placa,
                    numero_chasis=v_numero_chasis,
                    tipo=v_tipo,
                    linea=v_linea,
                    modelo=v_modelo,
                    cilindraje=v_cilindraje,
                    color=v_color,
                    servicio=v_servicio,
                    clase_vehiculo=v_clase_vehiculo,
                )
                messages.success(request, "El vehículo se insertó correctamente.")
                return redirect('listar_vehiculos') # Redirige tras éxito
            else:
                messages.error(request, "Por favor, diligencie todos los campos obligatorios.")

    return render(request, 'safeflow_app/vehiculo/insertar.html')

def listar_vehiculos(request):
    # Obtenemos todos los objetos de la tabla Vehiculos
    vehiculos = Vehiculos.objects.all()
    return render(request, 'safeflow_app/vehiculo/listar.html', {'vehiculos': vehiculos})

from django.shortcuts import render, redirect, get_object_or_404
from .models import Vehiculos

def actualizar_vehiculo(request, id):
    # Buscamos el vehículo en la base de datos (usando pk=id)
    vehiculo = get_object_or_404(Vehiculos, pk=id)
    
    if request.method == 'POST':
        # Actualizamos los campos con los nuevos datos recibidos
        vehiculo.placa = request.POST.get('placa')
        vehiculo.numero_chasis = request.POST.get('numero_chasis')
        vehiculo.tipo = request.POST.get('tipo')
        vehiculo.linea = request.POST.get('linea')
        vehiculo.modelo = request.POST.get('modelo')
        vehiculo.cilindraje = request.POST.get('cilindraje')
        vehiculo.color = request.POST.get('color')
        vehiculo.servicio = request.POST.get('servicio')
        vehiculo.clase_vehiculo = request.POST.get('clase_vehiculo')
        vehiculo.save() # Guardamos los cambios
        return redirect('listar_vehiculos') # Redirigimos al listado
    
    # Si es GET, enviamos el objeto al template para mostrar sus datos actuales
    return render(request, 'safeflow_app/vehiculo/actualizar.html', {'vehiculo': vehiculo})



def eliminar_vehiculo(request, id):
    # Buscamos el vehículo por su id (o pk)
    vehiculo = get_object_or_404(Vehiculos, pk=id)
    # Lo eliminamos de la base de datos
    vehiculo.delete()
    # Redirigimos de vuelta al listado
    return redirect('listar_vehiculos')