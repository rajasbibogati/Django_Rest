from django.urls import path
from.views import TeacherAPIView

urlpatterns = [
    path ("teachers/", TeacherAPIView.as_view(), name="teacher-list"),
]