from django.db import models

# Create your models here.

class FacultyModel(models.Model):
    
    faculty_name=models.CharField(null=True, max_length=100)
    designation=models.CharField(null=True, max_length=100)
    phone=models.CharField(null=True, max_length=100)
    email=models.EmailField(null=True, max_length=254)
    
    def __str__(self):
        return self.faculty_name
    
class DepartmentModel(models.Model):

    dept_name=models.CharField(null=True, max_length=100)
    dept_head=models.CharField(null=True, max_length=100)
    description=models.TextField(null=True)
   

    def __str__(self):
        return self.dept_name
    
    
class SubjectModel(models.Model):

    subject_code=models.CharField(null=True, max_length=100)
    subject_name=models.CharField(null=True, max_length=100)
    credits=models.TextField(null=True)
   

    def __str__(self):
        return self.subject_name
    
class StudentModel(models.Model):

    first_name=models.CharField(null=True, max_length=100)
    last_name=models.CharField(null=True, max_length=100)
    admission_date=models.DateField( auto_now_add=True)
    image=models.ImageField( upload_to="media/img",null=True)

    def __str__(self):
        return self.first_name        