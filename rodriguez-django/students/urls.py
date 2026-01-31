from django.urls import path
from . import views

urlpatterns=[
    path('',views.home, name="home"),
    path('home/',views.home, name="home_page"),
    path('create/',views.create_view, name="create"),
    path('add_student/',views.create_student, name="add_student"),
    path('delete/<int:student_id>/',views.delete_student, name="delete_student"),
    path('edit/<int:student_id>/',views.edit_view, name="edit_student"),
    path('update/<int:student_id>/',views.edit_student, name="update_student"),
]