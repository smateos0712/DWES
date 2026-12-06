from django.urls import path
from . import views

urlpatterns = [
    path("", views.portada, name="portada"),
    path("bares/", views.listado, name="listado"),
    path("bares/<int:pk>/", views.detalle, name="detalle"),
    # path("bares/<int:pk>/plato/", views.plato, name="plato"),
    path("bares/buscar/", views.buscar, name="buscar"),
    path("inspector/", views.inspector, name="inspector"),
    path("bares/sugerir/", views.sugerir, name="sugerir"),
    path("sugerir/gracias/", views.sugerencia_enviada, name="sugerencia_enviada"),
    path("portada-antigua/", views.portada_antigua,name="portada_antigua")
    # path("acerca/", views.acerca, name="acerca")
]