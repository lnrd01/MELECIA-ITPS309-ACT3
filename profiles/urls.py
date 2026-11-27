from django.urls import path

from . import views

urlpatterns = [
    path("", views.profile_view, name="profile"),
    path("edit/", views.edit_profile, name="edit_profile"),
    path("photo/", views.update_photo, name="update_photo"),
    path("post/", views.create_post, name="create_post"),
    path("post/<int:pk>/delete/", views.delete_post, name="delete_post"),
]
