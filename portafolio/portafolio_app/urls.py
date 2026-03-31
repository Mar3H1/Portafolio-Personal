from django.urls import path

from .views import (home_view, bienvenida_view, sobre_mi_view, 
                    valores_view, resumen_view, proyectos_view,
                    intereses_view, contacto_view, )

urlpatterns = [
    path('', home_view, name='home'),
    path('bienvenida', bienvenida_view, name='bienvenida'),
    path('sobre_mi', sobre_mi_view, name='sobre_mi'),
    path('valores', valores_view, name='valores'),
    path('resumen', resumen_view, name='resumen'),
    path('proyectos', proyectos_view, name='proyectos'),
    path('intereses', intereses_view, name='intereses'),
    path('contacto', contacto_view, name='contacto'),
]