from django.db import models

class Employee(models.Model):
    choices = [
        ("Developer","Developer"),
        ("Manager","Manager"),
        ("Tester","Tester")
    ]
    name = models.CharField(max_length=20)
    email = models.TextField()
    role = models.CharField(choices=choices , max_length=30)
    def __str__(self):
        return self.name
class Project(models.Model):
    title = models.CharField(max_length=20)
    discription = models.TextField()
    manager = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="projects")
    team_member = models.ManyToManyField(Employee,related_name="team_project")
    def __str__(self):
        return self.title
    
class Tasks(models.Model):
     choices = [
         ("Pending","Pending"),
         ("Completed","Completed")
     ]
     title = models.CharField(max_length=20)
     discription = models.TextField()
     project = models.ForeignKey(Project,on_delete=models.PROTECT)
     assigned_to = models.ForeignKey(Employee,on_delete=models.PROTECT,related_name="tasks")
     status = models.CharField(choices=choices,max_length=30)
     def __str__(self):
         return self.title

