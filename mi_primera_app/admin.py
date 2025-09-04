from django.contrib import admin
from .models import Comuna, Direccion, Autor, Nacionalidad

admin.site.register(Comuna)
admin.site.register(Direccion)
admin.site.register(Autor)
admin.site.register(Nacionalidad)
