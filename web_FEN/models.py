from django.db import models

class Department (models.Model):
    name = models.CharField(max_length=100)
    head = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name}"
    
class Specialty(models.Model):
    name = models.CharField(max_length=50)
    spec_code = models.CharField(max_length=5)
    description = models.TextField()
    coordinator_name = models.CharField(max_length=50)
    phone_num_coordinator = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, related_name="graduate_department", null=True)
    disciplines = models.TextField()

    def __str__(self):
        return f"{self.spec_code} {self.name}"
    
    def get_disciplines(self):
        return [d.strip() for d in self.disciplines.split(",")]

class Teacher(models.Model):
    name = models.CharField(max_length=50)
    academic_position = models.CharField(max_length=50)
    scientific_degree = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, related_name="department", null=True)

    def __str__(self):
        return f"{self.academic_position} {self.name}"
    
class HomePage(models.Model):
    title = models.CharField(max_length=255, default="Факультет економічних наук")
    content = models.TextField()
    contacts = models.TextField()

    def __str__(self):
        return self.title
