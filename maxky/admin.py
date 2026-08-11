from django.contrib import admin

from maxky.models import Course, Student

# Register your models here.
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Course._meta.fields]  # Dynamically display all fields of the Course model

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Student._meta.fields]  # Dynamically display all fields of the Student model