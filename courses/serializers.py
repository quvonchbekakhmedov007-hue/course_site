# =============================================================
#  courses/serializers.py  —  Ma'lumot validatsiya va konvertatsiya
# =============================================================
# Serializer nima qiladi?
#   1. Bazadan kelgan Python obyektini JSON'ga aylantiradi (response uchun)
#   2. Frontenddan kelgan JSON'ni tekshirib Python'ga aylantiradi (request uchun)
# FastAPI'dagi Pydantic Schema'ga o'xshaydi.

from rest_framework import serializers
from .models import Course, Enrollment


class CourseSerializer(serializers.ModelSerializer):
    """
    Course modeli uchun serializer.
    Barcha kurs ma'lumotlarini JSON'ga aylantiradi.
    """
    # Bu maydon o'qish uchun — kursga nechta kishi yozilganini ko'rsatadi
    enrollments_count = serializers.IntegerField(
        source='enrollments.count',
        read_only=True
    )

    class Meta:
        model  = Course
        fields = [
            'id',
            'title',
            'description',
            'instructor',
            'price',
            'created_at',
            'enrollments_count',
        ]
        read_only_fields = ['id', 'created_at']  # Bu maydonlarni foydalanuvchi o'zgartira olmaydi


class EnrollmentSerializer(serializers.ModelSerializer):
    """
    POST /enroll uchun serializer.
    Frontenddan {name, email, course_id} keladi.
    """
    # Kurs haqida ma'lumot nested ko'rinishda qaytarish uchun
    course_title = serializers.CharField(source='course.title', read_only=True)

    class Meta:
        model  = Enrollment
        fields = [
            'id',
            'name',
            'email',
            'course',        # Yozilganda course_id yuboriladi
            'course_title',  # Javobda kurs nomi ko'rinadi
            'enrolled_at',
        ]
        read_only_fields = ['id', 'enrolled_at', 'course_title']

    def validate_email(self, value):
        """
        Email formatini tekshiradi.
        DRF EmailField avtomatik tekshiradi, lekin bu yerda qo'shimcha tekshiruv qo'shish mumkin.
        """
        return value.lower().strip()  # Emailni kichik harfga o'tkazib tozalaydi

    def validate(self, data):
        """
        Bir email bir kursga ikki marta yozilmasligi uchun tekshiruv.
        Model darajasidagi unique_together bilan bir xil, lekin xatolik xabarini
        foydalanuvchiga tushunarli qilib qaytaradi.
        """
        email  = data.get('email')
        course = data.get('course')

        if Enrollment.objects.filter(email=email, course=course).exists():
            raise serializers.ValidationError(
                f"'{email}' email manzili bu kursga allaqachon yozilgan!"
            )
        return data