from django.contrib import admin
from django.urls import path, include
from usuarios import views as usuarios_views  # vistas de login/logout

urlpatterns = [
    path('admin/', admin.site.urls),

    # Login/Logout personalizado
    path('login/', usuarios_views.login_view, name='login'),
    path('logout/', usuarios_views.logout_view, name='logout'),

    # Paneles según rol
    path('panel/operador/', usuarios_views.panel_operador, name='panel_operador'),
    path('panel/mensualidad/', usuarios_views.panel_mensualidad, name='panel_mensualidad'),
    path('panel/administrador/', usuarios_views.panel_administrador, name='panel_administrador'),

    # Páginas generales
    path('pagina_principal/', usuarios_views.pagina_principal, name='pagina_principal'),
    path('pagina_prueba/', usuarios_views.pagina_prueba, name='pagina_prueba'),

    # URLs de la app parqueo (entrada, salida, panel operador)
    path('parqueo/', include('parqueo.urls')),
]

# Manejo de errores
handler403 = 'usuarios.views.handler403'
handler404 = 'usuarios.views.handler404'
