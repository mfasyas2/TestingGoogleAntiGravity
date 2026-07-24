from django.urls import path

from . import views

urlpatterns=[
    path("", views.default, name="default"), # tampilkan semua note yang ada
    path("<int:note_id>/detailnote", views.detailnote, name="detailnote"), # tampilkan isi dari suatu note
    path("<int:note_id>/modifynote", views.modifynote, name="modifynote"),
]