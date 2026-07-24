from django.urls import path

from . import views

urlpatterns=[
    path("", views.default, name="todo_default"),
]
