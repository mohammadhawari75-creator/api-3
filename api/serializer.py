from rest_framework import serializers
from .models import Tasks,Employee,Project

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = "__all__"

class TasksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tasks
        fields = "__all__"
class EmployeewithProjcts(serializers.ModelSerializer):
    projects = ProjectSerializer(many=True,read_only=True)
    class Meta:
          model = Project
          fields = "__all__" 