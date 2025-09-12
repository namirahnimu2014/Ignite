from django.contrib import admin
from .models import CTMark, AssignmentMark, QuizMark, FinalExamMarkSetup, FinalExamMark, CourseMark, SemesterResult, CGPARecord, AttendanceMark, MarkDistribution, LabMark, ThesisMark, FieldWorkMark

admin.site.register(CTMark)
admin.site.register(AssignmentMark)
admin.site.register(QuizMark)
admin.site.register(FinalExamMarkSetup)
admin.site.register(FinalExamMark)
admin.site.register(CourseMark)
admin.site.register(SemesterResult)
admin.site.register(CGPARecord)
admin.site.register(AttendanceMark)
admin.site.register(MarkDistribution)
admin.site.register(LabMark)
admin.site.register(ThesisMark)
admin.site.register(FieldWorkMark)