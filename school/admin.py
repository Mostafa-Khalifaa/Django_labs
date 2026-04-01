from django.contrib import admin
from .models import Student, Feedback , Subject , Grade

# Register your models here.

admin.site.register(Student)
admin.site.register(Feedback)
admin.site.register(Subject)
admin.site.register(Grade)

