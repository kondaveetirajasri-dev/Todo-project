from django.urls import path

from . import views

urlpatterns = [

    path('', views.taskList, name='tasks'),

    path(
        'task/<int:pk>/',
        views.taskDetail,
        name='task'
    ),

    path(
        'task-create/',
        views.taskCreate,
        name='task-create'
    ),

    path(
        'task-update/<int:pk>/',
        views.taskUpdate,
        name='task-update'
    ),

    path(
        'task-delete/<int:pk>/',
        views.taskDelete,
        name='task-delete'
    ),
]