
# =============================================================
#  courses/admin.py  —  Django Admin panelini sozlash
# =============================================================
# /admin/ sahifasida kurs va yozilishlarni qulay boshqarish uchun

from django.contrib import admin
from .models import Course, Enrollment


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Kurslar admin panelda quyidagicha ko'rinadi"""
    list_display  = ('id', 'title', 'instructor', 'price', 'created_at')
    search_fields = ('title', 'instructor')
    list_filter   = ('created_at',)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    """Yozilishlar admin panelda quyidagicha ko'rinadi"""
    list_display  = ('id', 'name', 'email', 'course', 'enrolled_at')
    search_fields = ('name', 'email')
    list_filter   = ('course',)
