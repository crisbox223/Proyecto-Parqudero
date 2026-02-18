from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Vehiculo, Mensualidad, VehiculoRegistrado
from django.db.models import Sum
from django.utils import timezone

@login_required
def registrar_entrada(request):
    # Solo operadores
    if request.user.rol != 'operador':
        return redirect('login')

    error = None
    info_vehiculo = None

    if request.method == 'POST':
        placa = request.POST.get('placa').upper()

        # Validar si ya está dentro
        if Vehiculo.objects.filter(placa=placa, activo=True).exists():
            error = 'Este vehículo ya está registrado en el parqueadero.'
        else:
            # Buscar en tabla de referencia (VehiculoRegistrado)
            info_vehiculo = VehiculoRegistrado.objects.filter(placa=placa).first()

            if info_vehiculo:
                es_mensual = Mensualidad.tiene_mensualidad_activa(placa)
                Vehiculo.objects.create(
                    placa=placa,
                    tipo=info_vehiculo.tipo.lower(),
                    registrado_por=request.user,
                    es_mensual=es_mensual
                )
                return redirect('panel_operador')

            # Vehículo nuevo → pedir tipo y nombre
            tipo = request.POST.get('tipo')
            nombre = request.POST.get('nombre')
            telefono = request.POST.get('telefono')

            if tipo in ['moto', 'carro'] and nombre:
                es_mensual = Mensualidad.tiene_mensualidad_activa(placa)
                Vehiculo.objects.create(
                    placa=placa,
                    tipo=tipo,
                    registrado_por=request.user,
                    es_mensual=es_mensual
                )
                # Guardar en tabla de referencia
                VehiculoRegistrado.objects.create(
                    placa=placa,
                    tipo=tipo,
                    nombre=nombre,
                    telefono=telefono
                )
                return redirect('panel_operador')
            else:
                error = 'Vehículo nuevo: complete tipo (moto/carro) y nombre del propietario.'

    return render(request, 'parqueo/registro_entrada.html', {
        'error': error,
        'info_vehiculo': info_vehiculo
    })
@login_required
def panel_operador(request):
    if request.user.rol != 'operador':
        return redirect('login')

    # Buscar por placa si hay GET
    placa_buscar = request.GET.get('placa', '').upper()
    if placa_buscar:
        vehiculos = Vehiculo.objects.filter(placa__icontains=placa_buscar, activo=True)
    else:
        vehiculos = Vehiculo.objects.filter(activo=True)

    total_recaudado = Vehiculo.objects.filter(
        hora_entrada__date=timezone.now().date()
    ).aggregate(Sum('valor_pagado'))['valor_pagado__sum'] or 0

    return render(request, 'parqueo/panel_operador.html', {
        'vehiculos': vehiculos,
        'total_recaudado': total_recaudado,
    })
