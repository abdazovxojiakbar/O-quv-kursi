from django.contrib import admin

from education.edu_models import Course, Teacher, Student

admin.site.register(Course)
admin.site.register(Teacher)
admin.site.register(Student)
