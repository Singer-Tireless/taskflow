from django.urls import path

from projects import views

app_name = "projects"

urlpatterns = [
    path("", views.project_list, name='project_list'),
    path("project/<int:project_id>/", views.project_detail, name='project_detail'),
    path("task/<int:task_id>/", views.task_detail, name='task_detail'),
    path("project/create/", views.project_create, name='project_create'),
    path("project/<int:project_id>/task/create/", views.task_create, name='task_create'),
    path("project/<int:project_id>/invite/", views.project_invite, name='project_invite'),
    path("task/<int:task_id>/status/", views.task_change_status, name='task_change_status'),
    path("api/tasks/<int:task_id>/status/", views.TaskStatusUpdateAPIView.as_view(), name='api_task_status'),
    path("task/<int:task_id>/edit/", views.task_edit, name='task_edit'),
    path("task/<int:task_id>/delete/", views.task_delete, name='task_delete'),
]
