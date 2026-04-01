from rest_framework import serializers
from .models import Student, Subject, Grade


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Student
        fields = ['id', 'name', 'age', 'email', 'image', 'date_added']
        read_only_fields = ['id', 'date_added']


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Subject
        fields = ['id', 'name', 'description', 'date_added']
        read_only_fields = ['id', 'date_added']


class GradeSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.name', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)

    class Meta:
        model  = Grade
        fields = ['id', 'student', 'student_name', 'subject', 'subject_name', 'grade']
        read_only_fields = ['id', 'student_name', 'subject_name']