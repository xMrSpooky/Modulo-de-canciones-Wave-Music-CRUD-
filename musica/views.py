from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Cancion
from .forms import CancionForm


def lista_canciones(request):
    qs = Cancion.objects.select_related('artista', 'album', 'genero')
    paginator = Paginator(qs, 10)  # 10 canciones por página
    canciones = paginator.get_page(request.GET.get('page'))
    return render(request, 'musica/lista.html', {'canciones': canciones})


def crear_cancion(request):
    if request.method == 'POST':  # el usuario envió el formulario
        form = CancionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('musica:lista')
    else:  # GET: mostrar el formulario vacío
        form = CancionForm()
    return render(request, 'musica/formulario.html',
                  {'form': form, 'titulo': 'Nueva canción'})


def editar_cancion(request, pk):
    cancion = get_object_or_404(Cancion, pk=pk)
    if request.method == 'POST':
        form = CancionForm(request.POST, instance=cancion)
        if form.is_valid():
            form.save()
            return redirect('musica:lista')
    else:
        form = CancionForm(instance=cancion)
    return render(request, 'musica/formulario.html',
                  {'form': form, 'titulo': f'Editar "{cancion.titulo}"'})


def eliminar_cancion(request, pk):
    cancion = get_object_or_404(Cancion, pk=pk)
    if request.method == 'POST':  # llega solo si el usuario pulsó "Aceptar"
        cancion.delete()
        return redirect('musica:lista')
    return redirect('musica:lista')

# Create your views here.
