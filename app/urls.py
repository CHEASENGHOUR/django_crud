from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="student_list"),
    path("create/", views.create, name="student_create"),
    path("edit/<int:pk>/", views.edit, name="student_edit"),
    path("delete/<int:pk>/", views.delete, name="student_delete")
]
