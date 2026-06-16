from django.db import models


class Autor(models.Model):
    nome = models.CharField(max_length=150)
    nacionalidade = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nome

class Genero(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Livro(models.Model):
    titulo = models.CharField(max_length=255)
    ano_publicacao = models.IntegerField()

    autor = models.ForeignKey(Autor, on_delete=models.PROTECT)

    generos = models.ManyToManyField(Genero, blank=True)

    def __str__(self):
        return self.titulo
