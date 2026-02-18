# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from .decorators import role_required  # decorador que valida roles
from .models import Usuario  # tu modelo de usuario personalizado

# --------------------------
# LOGIN / LOGOUT
# --------------------------

def login_view(request):
    """
    Maneja el inicio de sesión y redirige automáticamente según rol
    """
    if request.user.is_authenticated:
        # Si el usuario ya está logueado, lo redirigimos a su panel
        return redirect_rol(request.user)

    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect_rol(user)
        else:
            error = 'Usuario o contraseña incorrectos.'

    return render(request, 'usuarios/login.html', {'error': error})


def logout_view(request):
    """
    Cierra la sesión del usuario y lo redirige al login
    """
    logout(request)
    return redirect('login')


def redirect_rol(user):
    """
    Redirige al usuario a su panel según el rol
    """
    if user.rol == 'operador':
        return redirect('panel_operador')
    elif user.rol == 'contabilidad':
        return redirect('panel_mensualidad')
    elif user.rol == 'administrador':
        return redirect('panel_administrador')
    else:
        return redirect('pagina_principal')


# --------------------------
# VISTAS PROTEGIDAS POR ROL
# --------------------------

@login_required
@role_required(allowed_roles=['operador'])
def panel_operador(request):
    """
    Panel exclusivo para operadores
    """
    return render(request, 'parqueo/panel_operador.html', {'usuario': request.user})


@login_required
@role_required(allowed_roles=['contabilidad'])
def panel_mensualidad(request):
    """
    Panel exclusivo para el área de contabilidad/mensualidad
    """
    return render(request, 'parqueo/panel_mensualidad.html', {'usuario': request.user})


@login_required
@role_required(allowed_roles=['administrador'])
def panel_administrador(request):
    """
    Panel exclusivo para administradores
    """
    return render(request, 'parqueo/panel_administrador.html', {'usuario': request.user})


# --------------------------
# PÁGINAS GENERALES
# --------------------------

@login_required
def pagina_principal(request):
    """
    Página general para usuarios sin un rol específico
    """
    return render(request, 'usuarios/base.html')


def pagina_prueba(request):
    """
    Página de prueba simple
    """
    return HttpResponse("¡Esta prueba funciona!")


# --------------------------
# MANEJO DE ERRORES
# --------------------------

def handler403(request, exception=None):
    """
    Página de error 403 - acceso prohibido
    """
    return render(request, 'usuarios/403.html', status=403)


def handler404(request, exception=None):
    """
    Página de error 404 - página no encontrada
    """
    return render(request, 'usuarios/404.html', status=404)
