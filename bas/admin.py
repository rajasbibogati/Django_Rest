from django.contrib import admin

from bas.models import Course, Teacher

# Register your models here.
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Course._meta.fields]  # Dynamically display all fields of the Course model

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Teacher._meta.fields]  # Dynamically display all fields of the Teacher model