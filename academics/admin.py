from django.contrib import admin
from .models import Hall, Semester, Routine, CourseResource, ScheduleItem

admin.site.register(Hall)
admin.site.register(Semester)
admin.site.register(Routine)
admin.site.register(CourseResource)
admin.site.register(ScheduleItem)