from django.db import models


class Artista(models.Model):
    nombre = models.CharField(max_length=100)
    pais = models.CharField(max_length=60, blank=True)

    def __str__(self):
        return self.nombre


class Genero(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre


class Album(models.Model):
    titulo = models.CharField(max_length=150)
    anio_lanzamiento = models.PositiveIntegerField()
    artista = models.ForeignKey(Artista, on_delete=models.CASCADE, related_name='albumes')

    def __str__(self):
        return f"{self.titulo} ({self.anio_lanzamiento})"


class Cancion(models.Model):
    FORMATO_CHOICES = [
        ('mp3', 'MP3'),
        ('wav', 'WAV'),
        ('flac', 'FLAC'),
    ]

    titulo = models.CharField(max_length=150)
    duracion_segundos = models.PositiveIntegerField()
    numero_pista = models.PositiveIntegerField()
    formato = models.CharField(max_length=10, choices=FORMATO_CHOICES, default='mp3')
    fecha_agregada = models.DateField(auto_now_add=True)

    artista = models.ForeignKey(Artista, on_delete=models.CASCADE, related_name='canciones')
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='canciones')
    genero = models.ForeignKey(Genero, on_delete=models.SET_NULL, null=True, related_name='canciones')

    def __str__(self):
        return f"{self.titulo} — {self.artista.nombre}"