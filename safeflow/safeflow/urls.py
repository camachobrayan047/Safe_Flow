
from django.contrib import admin
from django.urls import path
from safeflow_app.views import insertar_vehiculo,listar_vehiculos,actualizar_vehiculo,mostrar_pagina_inicio,eliminar_vehiculo

urlpatterns = [
    path('', mostrar_pagina_inicio, name='inicio'),
    path('admin/', admin.site.urls),
    path('insertar/vehiculo/',insertar_vehiculo, name='registrar_vehiculo'),
    path('vehiculos/', listar_vehiculos, name='listar_vehiculos'),
    path('actualizar/vehiculo/<str:id>/', actualizar_vehiculo, name='actualizar_vehiculo'),
    path('eliminar/vehiculo/<str:id>/', eliminar_vehiculo, name='eliminar_vehiculo'),
]



