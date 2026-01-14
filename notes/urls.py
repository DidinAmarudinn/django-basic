from django.urls import path
from . import views

urlpatterns = [
    path("notes/", views.NoteList.as_view(), name='note-list'),
    path("notes/<uuid:pk>/", views.NoteDetails.as_view(), name='note-detail')
]