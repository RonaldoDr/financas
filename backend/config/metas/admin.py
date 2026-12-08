from django.contrib import admin

from .models import MetaEconomia


@admin.register(MetaEconomia)
class MetaEconomiaAdmin(admin.ModelAdmin):
    list_display = ("nome", "valor_alvo", "valor_guardado", "data_limite")
    search_fields = ("nome",)
    list_filter = ("data_limite",)
