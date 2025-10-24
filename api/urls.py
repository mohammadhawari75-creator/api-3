from django.urls import path
from . import views
urlpatterns = [
    path('employess/',views.get_employee,name="employees"),
    path('add_employee/',views.add_employee,name="add_employee"),
    path('update_employee/<int:pk>',views.update_employee,name="update_employee"),
    path('delete_employee/<int:pk>',views.delete_employee,name="delete_employee"),
    path('projects/',views.get_project,name="projects"),
    path('add_project/',views.add_project,name="add_project"),
    path('update_project/<int:pk>',views.update_project,name="update_project"),
    path('delete_project/<int:pk>',views.delete_project,name="delete_project"),
    path('tasks/',views.get_task,name="tasks"),
    path('add_task/',views.add_task,name="add_task"),
    path('update_task/<int:pk>',views.update_task,name="update_task"),
    path('delete_task/<int:pk>',views.delete_task,name="delete_task"),
    path('project/<int:id>',views.get_Projectswith_manager_team,name='project'),
    path('get_employeewith_projects',views.get_employeewith_projects,name="get_employeewith_projects"),
    path('add_member_to_project/<int:pk>',views.add_member_to_project,name="add_member_to_project"),
    path('new_task_old_member/<int:pk>/<int:id>',views.new_task_old_member,name="new_task_old_member"),
    path("update_status/<int:pk>",views.update_status,name="update_status")
]