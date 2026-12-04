from django.contrib import admin
from .models import Student

@admin.register(Student)
class studentAdmin(admin.ModelAdmin):
    list_didplay = ('name', 'age')
