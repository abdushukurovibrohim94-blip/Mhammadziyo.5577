from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "age", "course")
    list_display_links = ("id", "name")
    list_filter = ("course",)
    search_fields = ("name", "course")
    ordering = ("name",)




