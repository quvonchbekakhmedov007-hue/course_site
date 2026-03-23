# =============================================================
#  courses/urls.py  —  API endpoint'lar ro'yxati
# =============================================================
# Bu yerda har bir URL qaysi View'ga bog'liqligini ko'rsatamiz.

from django.urls import path
from . import views

urlpatterns = [
    # GET  /api/courses/          → Barcha kurslar
    path('courses/', views.CourseListView.as_view(), name='course-list'),

    # GET  /api/courses/1/        → Bitta kurs (ID=1)
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),

    # POST /api/enroll/           → Kursga yozilish
    path('enroll/', views.EnrollView.as_view(), name='enroll'),

    # GET  /api/courses/1/students/  → Kurs o'quvchilari (BONUS)
    path('courses/<int:pk>/students/', views.CourseStudentsView.as_view(), name='course-students'),
]