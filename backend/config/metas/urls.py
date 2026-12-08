from django.urls import path

from .views import metas_lista


urlpatterns = [
    path("metas/", metas_lista, name="metas_lista"),
]
