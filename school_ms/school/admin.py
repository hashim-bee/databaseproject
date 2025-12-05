from django.contrib import admin

# Register your models here.
from . models import *
admin.site.register(profile)
admin.site.register(Teacher)
admin.site.register(Course)
admin.site.register(Student)