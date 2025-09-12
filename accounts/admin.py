from django.contrib import admin
from .models import User, StudentProfile, FacultyProfile, Course, CourseAssignment, StudentCourseEnrollment

admin.site.register(User)
admin.site.register(StudentProfile)
admin.site.register(FacultyProfile)
admin.site.register(Course)
admin.site.register(CourseAssignment)
admin.site.register(StudentCourseEnrollment)