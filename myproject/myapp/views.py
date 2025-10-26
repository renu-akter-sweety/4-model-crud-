from django.shortcuts import render,redirect
from myapp.models import *


def homepage(req):
    return render(req,"home.html")

def facultypage(req):
    faculty_data=FacultyModel.objects.all()
    if req.method=='POST':
        FacultyModel.objects.create(
    
        faculty_name=req.POST.get('faculty_name'),
        designation=req.POST.get('designation'),
        phone=req.POST.get('phone'),
        email=req.POST.get('email'),
        )
        return redirect('facultyurl')

    context={
        'faculty_data':faculty_data,
    }    
    return render(req,"faculty.html",context)

def departmentpage(req):
    
    dept_data=DepartmentModel.objects.all()
    
    if req.method=='POST':
        DepartmentModel.objects.create(
    
        dept_name=req.POST.get('dept_name'),
        dept_head=req.POST.get('dept_head'),
        description=req.POST.get('description'),
        
        )
        return redirect('departmenturl')
    context={
        'dept_data':dept_data,
    }
    
    return render(req,"department.html",context)



def subjectpage(req):
    subject_data=SubjectModel.objects.all()
    if req.method=='POST':
        SubjectModel.objects.create(
    
        subject_code=req.POST.get('subject_code'),
        subject_name=req.POST.get('subject_name'),
        credits=req.POST.get('credits'),
        
        )
        return redirect('subjecturl')
    context={
        'subject_data':subject_data,
    }    
    return render(req,"subject.html",context)


def studentpage(req):
    student_data=StudentModel.objects.all()
    if req.method=='POST':
        StudentModel.objects.create(
    
        first_name=req.POST.get('first_name'),
        last_name=req.POST.get('last_name'),
        admission_date=req.POST.get('admission_date'),
        image=req.FILES.get('image'),
        
        )
        return redirect('studenturl')
    context={
        'student_data':student_data,
    }    
    
    
    
    return render(req,"student.html",context)


def editstudentpage(req,id):
    student_data=StudentModel.objects.get(id=id)
    if req.method=='POST':
        
    
       student_data.first_name=req.POST.get('first_name'),
       student_data.last_name=req.POST.get('last_name'),
       student_data.admission_date=req.POST.get('admission_date'),
       student_data.image=req.FILES.get('image'),
       
       student_data.save
        
       return redirect('studenturl')
    context={
        'student_data':student_data,
    }    
    
    
    
    return render(req,"editstudent.html",context) 
def deletestudentpage(req,id):
    StudentModel.objects.get(id=id).delete()
    return redirect('studenturl')
    
        