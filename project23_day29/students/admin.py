from django.contrib import admin
from .models import Student


# admin.site.register(Student)

@admin.register(Student)
class studentAdmin(admin.ModelAdmin):
    list_display = ('name', 'city')
    search_fields = ('name',)
    list_filter = ('age',)
