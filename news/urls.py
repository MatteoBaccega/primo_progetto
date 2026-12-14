from django.urls import path
from .views import home,articoloDetailView,listaArticoli,queryBase,giornalistaDetailView

app_name = 'news'

urlpatterns = [
    path('', home, name="index"),
    path("articoli/<int:pk>", articoloDetailView, name="aticolo_detail"),
    path('lista_articoli/<int:pk>',listaArticoli,name='lista_articoli_giornalista'),
    path('lista_articoli/',listaArticoli, name='lista_articoli'),
    path('queryBase/',queryBase, name='queryBase'),
    path('giornalista_detail/<int:pk>',giornalistaDetailView,name='giornalista_detail' )
]
