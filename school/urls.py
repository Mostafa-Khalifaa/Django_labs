from django.urls import path
from school.views import (
    home,
    students, student_delete, student_update,
    subjects, subject_delete, subject_update,
    grades,   grade_delete,   grade_update,
    contact,
)

urlpatterns = [
    path('',                          home,           name='home'),
    path('students/',                 students,       name='students'),
    path('students_delete/<int:id>/', student_delete, name='student_delete'),
    path('students_update/<int:id>/', student_update, name='student_update'),
    path('subjects/',                 subjects,       name='subjects'),
    path('subjects_delete/<int:id>/', subject_delete, name='subject_delete'),
    path('subjects_update/<int:id>/', subject_update, name='subject_update'),
    path('grades/',                   grades,         name='grades'),
    path('grades_delete/<int:id>/',   grade_delete,   name='grade_delete'),
    path('grades_update/<int:id>/',   grade_update,   name='grade_update'),
    path('contact/',                  contact,        name='contact'),
]