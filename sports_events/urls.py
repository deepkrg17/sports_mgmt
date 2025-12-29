from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("students/", views.students, name="students"),
    path("evnt/<int:id>", views.event, name="evnt"),
    path("results/", views.results, name="results"),
]
