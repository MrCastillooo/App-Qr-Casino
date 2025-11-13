from django.contrib import admin
from .models import Documento, Pozo

@admin.register(Documento)
class DocumentoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'descripcion')
    search_fields = ('titulo',)

@admin.register(Pozo)
class PozoAdmin(admin.ModelAdmin):
    list_display = ('n_pozo', 'nombre', 'modelo', 'base', 'tope')
    search_fields = ('n_pozo', 'nombre', 'modelo')