from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Tasks,Project,Employee
from.serializer import TasksSerializer,ProjectSerializer,EmployeeSerializer
#------Card-----#
#----Employee---#
@api_view(['GET'])
def get_employee(request):
    employees = Employee.objects.all()
    serializer  = EmployeeSerializer(employees,many = True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
@api_view(['POST'])
def add_employee(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
@api_view(['PUT'])
def update_employee(request,pk):
    employee = Employee.objects.get(pk=pk)
    serializer = EmployeeSerializer(employee,data =request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response(serializer.errors,status=status.HTTP_304_NOT_MODIFIED)
@api_view(["DELETE"])
def delete_employee(request,pk):
    employee = Employee.objects.get(pk=pk)
    employee.delete()
    return Response(status=status.HTTP_202_ACCEPTED)



#-----Project----#
@api_view(['GET'])
def get_project(request):
    projects = Project.objects.all()
    serializer  = ProjectSerializer(projects,many = True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
@api_view(['POST'])
def add_project(request):
    serializer = ProjectSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
@api_view(['PUT'])
def update_project(request,pk):
    project = Project.objects.get(pk=pk)
    serializer = ProjectSerializer(project,data =request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response(serializer.errors,status=status.HTTP_304_NOT_MODIFIED)
@api_view(["DELETE"])
def delete_project(request,pk):
    project = Project.objects.get(pk=pk)
    project.delete()
    return Response(status=status.HTTP_202_ACCEPTED)

#------Tasks-----#
@api_view(['GET'])
def get_task(request):
    tasks = Tasks.objects.all()
    serializer  = TasksSerializer(tasks,many = True)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
@api_view(['POST'])
def add_task(request):
    serializer = TasksSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
@api_view(['PUT'])
def update_task(request,pk):
    task = Tasks.objects.get(pk=pk)
    serializer = TasksSerializer(task,data =request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response(serializer.errors,status=status.HTTP_304_NOT_MODIFIED)
@api_view(["DELETE"])
def delete_task(request,pk):
    task = Project.objects.get(pk=pk)
    task.delete()
    return Response(status=status.HTTP_202_ACCEPTED)
#-----endcard----#


@api_view(["GET"])
def get_Projectswith_manager_team(request,pk):
    project = Project.objects.get(pk=pk)
    serializer = ProjectSerializer(project) 
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)

@api_view(["GET"])
def get_employeewith_projects(request,pk):
    employee = Employee.objects.get(pk=pk)
    serializer = EmployeeSerializer(employee)
    return Response(serializer.data,status=status.HTTP_202_ACCEPTED)

@api_view(['POST'])
def add_member_to_project(request,pk):
    project = Project.objects.get(pk=pk)
    m_id = request.data.get('team_member')
    member = Employee.objects.get(pk=m_id)
    project.team_member.add(member)
    return Response(status=status.HTTP_202_ACCEPTED)

@api_view(["POST"])
def new_task_old_member(request,pk,id):
    project = Project.objects.get(pk=pk)
    member = Employee.objects.get(pk=id)
    data = request.data.copy()
    data["project"] = project.pk
    data["assigned_to"] = member.pk
    serializer = TasksSerializer(data = data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_406_NOT_ACCEPTABLE)

@api_view(["PUT"])
def update_status(request,pk):
    task = Tasks.objects.get(pk=pk)
    serializer = TasksSerializer(task,data=request.data,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response(status=status.HTTP_304_NOT_MODIFIED)

