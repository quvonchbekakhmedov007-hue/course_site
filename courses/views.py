# =============================================================
#  courses/views.py  —  API mantiqiy qismi (Controller)
# =============================================================
# View nima qiladi?
#   - So'rovni qabul qiladi
#   - Bazadan ma'lumot oladi yoki yozadi
#   - JSON javob qaytaradi

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Course, Enrollment
from .serializers import CourseSerializer, EnrollmentSerializer


# ------------------------------------------------------------------
# GET /api/courses/  —  Barcha kurslar ro'yxati
# ------------------------------------------------------------------
class CourseListView(APIView):
    """
    Barcha kurslarni qaytaradi.

    GET /api/courses/
    Response: [ {id, title, description, instructor, price, ...}, ... ]

    Qo'shimcha: ?search=python deb qidirish mumkin
    """

    def get(self, request):
        courses = Course.objects.all()

        # Agar URL'da ?search=... bo'lsa, kurs nomini qidiramiz
        search = request.query_params.get('search')
        if search:
            courses = courses.filter(title__icontains=search)

        serializer = CourseSerializer(courses, many=True)
        return Response({
            'count':   courses.count(),
            'results': serializer.data,
        })


# ------------------------------------------------------------------
# GET /api/courses/{id}/  —  Bitta kurs
# ------------------------------------------------------------------
class CourseDetailView(APIView):
    """
    Berilgan ID bo'yicha bitta kursni qaytaradi.

    GET /api/courses/1/
    Response: {id, title, description, instructor, price, enrollments_count, ...}
    """

    def get(self, request, pk):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            # Kurs topilmasa 404 xatolik qaytaramiz
            return Response(
                {'error': f"ID={pk} bo'lgan kurs topilmadi."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CourseSerializer(course)
        return Response(serializer.data)


# ------------------------------------------------------------------
# POST /api/enroll/  —  Kursga yozilish
# ------------------------------------------------------------------
class EnrollView(APIView):
    """
    Foydalanuvchini kursga yozadi.

    POST /api/enroll/
    Request body:
        {
            "name":      "Ali Valiyev",
            "email":     "ali@example.com",
            "course":    1
        }

    Response (201 Created):
        {
            "id":           1,
            "name":         "Ali Valiyev",
            "email":        "ali@example.com",
            "course":       1,
            "course_title": "Python Basics",
            "enrolled_at":  "2024-01-15T10:30:00Z"
        }
    """

    def post(self, request):
        serializer = EnrollmentSerializer(data=request.data)

        if serializer.is_valid():
            # Validatsiya muvaffaqiyatli — bazaga saqlaymiz
            enrollment = serializer.save()
            return Response(
                {
                    'message':    f"'{enrollment.name}' muvaffaqiyatli yozildi!",
                    'enrollment': serializer.data,
                },
                status=status.HTTP_201_CREATED
            )

        # Validatsiya xatoliklari — 400 Bad Request
        return Response(
            {'errors': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )


# ------------------------------------------------------------------
# GET /api/courses/{id}/students/  —  Kurs o'quvchilari (BONUS)
# ------------------------------------------------------------------
class CourseStudentsView(APIView):
    """
    Berilgan kursga yozilgan barcha o'quvchilarni qaytaradi.
    Admin foydalanishi uchun.

    GET /api/courses/1/students/
    """

    def get(self, request, pk):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response(
                {'error': f"ID={pk} bo'lgan kurs topilmadi."},
                status=status.HTTP_404_NOT_FOUND
            )

        enrollments = Enrollment.objects.filter(course=course)
        serializer  = EnrollmentSerializer(enrollments, many=True)

        return Response({
            'course':   course.title,
            'count':    enrollments.count(),
            'students': serializer.data,
        })

