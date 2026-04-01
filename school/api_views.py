from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response   import Response
from rest_framework.views      import APIView
from rest_framework.viewsets   import ModelViewSet
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

from .models      import Student, Subject, Grade
from .serializers import StudentSerializer, SubjectSerializer, GradeSerializer

@api_view(['GET', 'POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def student_list(request):

    if request.method == 'GET':
        min_grade = request.GET.get('min_grade')
        students  = Student.objects.all()

        if min_grade:
            from django.db.models import Sum
            students = Student.objects.annotate(
                total=Sum('grades__grade')
            ).filter(total__gte=int(min_grade))

        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def student_detail(request, pk):

    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = StudentSerializer(instance=student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == 'PATCH':
        serializer = StudentSerializer(instance=student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == 'DELETE':
        student.delete()
        return Response(status=204)


class SubjectListView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        search   = request.GET.get('search', '')
        if search:
            subjects = Subject.objects.filter(name__icontains=search)
        else:
            subjects = Subject.objects.all()
        serializer = SubjectSerializer(subjects, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SubjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class SubjectDetailView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Subject.objects.get(pk=pk)
        except Subject.DoesNotExist:
            return None

    def get(self, request, pk):
        subject = self.get_object(pk)
        if subject is None:
            return Response({'error': 'Not found'}, status=404)
        serializer = SubjectSerializer(subject)
        return Response(serializer.data)

    def put(self, request, pk):
        subject = self.get_object(pk)
        if subject is None:
            return Response({'error': 'Not found'}, status=404)
        serializer = SubjectSerializer(instance=subject, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def patch(self, request, pk):
        subject = self.get_object(pk)
        if subject is None:
            return Response({'error': 'Not found'}, status=404)
        serializer = SubjectSerializer(instance=subject, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        subject = self.get_object(pk)
        if subject is None:
            return Response({'error': 'Not found'}, status=404)
        subject.delete()
        return Response(status=204)

class GradeViewSet(ModelViewSet):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    queryset         = Grade.objects.all()
    serializer_class = GradeSerializer

    def get_queryset(self):
        queryset   = Grade.objects.all()
        student_id = self.request.GET.get('student_id')
        subject_id = self.request.GET.get('subject_id')
        if student_id:
            queryset = queryset.filter(student__id=student_id)
        if subject_id:
            queryset = queryset.filter(subject__id=subject_id)
        return queryset