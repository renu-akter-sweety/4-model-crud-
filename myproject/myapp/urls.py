
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from myapp.views import *

urlpatterns = [


path("",homepage,name='homeurl'),
path("facultyurl/",facultypage,name='facultyurl'),
path("departmenturl/",departmentpage,name='departmenturl'),
path("subjecturl/",subjectpage,name='subjecturl'),
path("studenturl/",studentpage,name='studenturl'),
#editstudent
path("editstudenturl/<int:id>",editstudentpage,name='editstudenturl'),
path("deletestudenturl/<int:id>",deletestudentpage,name='deletestudenturl'),

]
