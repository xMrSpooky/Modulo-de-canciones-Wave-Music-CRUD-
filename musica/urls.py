from django.urls import path
from . import views

app_name = 'musica'

urlpatterns = [
    path('', views.lista_canciones, name='lista'),
    path('nueva/', views.crear_cancion, name='crear'),
    path('<int:pk>/editar/', views.editar_cancion, name='editar'),
    path('<int:pk>/eliminar/', views.eliminar_cancion, name='eliminar'),
]