from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Student, Subject, Grade, Feedback


def home(request):
    if not request.session.get('user_name'):
        return redirect('login')
    user_name = request.session.get('user_name')
    return render(request, 'home.html', {'user_name': user_name})

def students(request):
    if not request.session.get('user_name'):
        return redirect('login')

    if request.method == 'GET':
        all_students = Student.objects.all()
        return render(request, 'students.html', {'students': all_students})

    elif request.method == 'POST':
        name  = request.POST.get('name')
        age   = request.POST.get('age')
        email = request.POST.get('email')
        image = request.FILES.get('image')
        Student.objects.create(name=name, age=age, email=email, image=image)
        return redirect('students')


def student_delete(request, id):
    if not request.session.get('user_name'):
        return redirect('login')
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('students')

def student_update(request, id):
    if not request.session.get('user_name'):
        return redirect('login')
    student = Student.objects.get(id=id)
    
    if request.method == 'GET':
        return render(request, 'student_update.html', {'student': student})
    
    elif request.method == 'POST':
        student.name  = request.POST.get('name')
        student.age   = request.POST.get('age')
        student.email = request.POST.get('email')
        image = request.FILES.get('image')
        if image:
            student.image = image
        student.save()
        return redirect('students')

def subjects(request):
    if not request.session.get('user_name'):
        return redirect('login')
    search_query = request.GET.get('search', '')

    if request.method == 'GET':
        if search_query:
            all_subjects = Subject.objects.filter(name__icontains=search_query)
        else:
            all_subjects = Subject.objects.all()
        return render(request, 'subjects.html', {
            'subjects':     all_subjects,
            'search_query': search_query,
        })

    elif request.method == 'POST':
        name        = request.POST.get('name')
        description = request.POST.get('description')
        Subject.objects.create(name=name, description=description)
        return redirect('subjects')

def subject_delete(request, id):
    if not request.session.get('user_name'):
        return redirect('login')
    subject = Subject.objects.get(id=id)
    subject.delete()
    return redirect('subjects')

def subject_update(request, id):
    if not request.session.get('user_name'):
        return redirect('login')
    subject = Subject.objects.get(id=id)
    
    if request.method == 'GET':
        return render(request, 'subject_update.html', {'subject': subject})
        
    elif request.method == 'POST':
        subject.name = request.POST.get('name')
        subject.description = request.POST.get('description')
        subject.save()
        return redirect('subjects')

def grades(request):
    if not request.session.get('user_name'):
        return redirect('login')

    search_query = request.GET.get('search', '')
    all_students = Student.objects.all()
    all_subjects = Subject.objects.all()

    if request.method == 'GET':
        if search_query:
            all_grades = Grade.objects.filter(
                Q(student__name__icontains=search_query) |
                Q(subject__name__icontains=search_query)
            )
        else:
            all_grades = Grade.objects.all()

        return render(request, 'grades.html', {
            'grades':       all_grades,
            'all_students': all_students,
            'all_subjects': all_subjects,
            'search_query': search_query,
        })

    elif request.method == 'POST':
        student_id = request.POST.get('student_id')
        subject_id = request.POST.get('subject_id')
        grade      = request.POST.get('grade')
        student    = Student.objects.get(id=student_id)
        subject    = Subject.objects.get(id=subject_id)
        Grade.objects.create(student=student, subject=subject, grade=grade)
        return redirect('grades')


def grade_delete(request, id):
    if not request.session.get('user_name'):
        return redirect('login')
    grade = Grade.objects.get(id=id)
    grade.delete()
    return redirect('grades')

def grade_update(request, id):
    if not request.session.get('user_name'):
        return redirect('login')
    grade = Grade.objects.get(id=id)
    
    if request.method == 'GET':
        all_students = Student.objects.all()
        all_subjects = Subject.objects.all()
        return render(request, 'grade_update.html', {
            'grade': grade,
            'all_students': all_students,
            'all_subjects': all_subjects
        })
        
    elif request.method == 'POST':
        student_id = request.POST.get('student_id')
        subject_id = request.POST.get('subject_id')
        grade_val  = request.POST.get('grade')
        grade.student = Student.objects.get(id=student_id)
        grade.subject = Subject.objects.get(id=subject_id)
        grade.grade   = grade_val
        grade.save()
        return redirect('grades')

def contact(request):
    if request.method == 'GET':
        return render(request, 'contact.html')
    elif request.method == 'POST':
        email   = request.POST.get('email')
        message = request.POST.get('message')
        Feedback.objects.create(email=email, message=message)
        return render(request, 'contact.html', {'msg': 'Your message was sent!'})