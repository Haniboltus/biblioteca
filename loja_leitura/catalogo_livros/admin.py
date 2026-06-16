from django.contrib import admin
from .models import Livro
from .models import Autor
from .models import Genero

admin.site.register(Livro)
admin.site.register(Autor)
admin.site.register(Genero)
