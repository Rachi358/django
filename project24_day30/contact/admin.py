from django.contrib import admin

from .models import Contact

@admin.register(Contact)
class ContactDetails(admin.ModelAdmin):
    list_display = ('name', 'message', 'created_at')
