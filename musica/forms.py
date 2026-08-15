from django import forms
from .models import Cancion


class CancionForm(forms.ModelForm):
    class Meta:
        model = Cancion
        # fecha_agregada NO va: es automática (auto_now_add)
        fields = ['titulo', 'duracion_segundos', 'numero_pista', 'formato',
                  'artista', 'album', 'genero']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'duracion_segundos': forms.NumberInput(attrs={'class': 'form-control'}),
            'numero_pista': forms.NumberInput(attrs={'class': 'form-control'}),
            'formato': forms.Select(attrs={'class': 'form-select'}),
            'artista': forms.Select(attrs={'class': 'form-select'}),
            'album': forms.Select(attrs={'class': 'form-select'}),
            'genero': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'duracion_segundos': 'Duración (segundos)',
            'numero_pista': 'Número de pista',
        }

    def clean(self):
        cleaned = super().clean()
        artista = cleaned.get('artista')
        album = cleaned.get('album')
        # Regla de negocio: el álbum debe pertenecer al artista elegido
        if artista and album and album.artista_id != artista.id:
            raise forms.ValidationError(
                'El álbum seleccionado no pertenece al artista seleccionado.')
        return cleaned