from django.urls import path
from .views import *
urlpatterns=[
    path("home",cadlistview.as_view(),name="student_list1"),
    path("Create",cadcreateview.as_view(),name="student_create"),
    path("upadte/<int:pk>",cadupdateview.as_view(),name="student_update"),
    path("delete/<int:pk>",caddeleteview.as_view(),name="student_delete"),



]