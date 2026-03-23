
# Create your models here.
# =============================================================
#  courses/models.py  —  Ma'lumotlar bazasi jadvallari
# =============================================================
# Har bir class = bitta jadval (table) bazada.

from django.db import models


class Course(models.Model):
    """
    COURSES jadvali — Kurslar haqida ma'lumot saqlaydi.

    Maydonlar:
        title       — Kurs nomi (max 200 belgi)
        description — Kurs tavsifi
        instructor  — O'qituvchi ismi
        price       — Narxi (0 bo'lsa bepul)
        created_at  — Yaratilgan vaqt (avtomatik)
    """
    title       = models.CharField(max_length=200, verbose_name="Kurs nomi")
    description = models.TextField(verbose_name="Tavsif")
    instructor  = models.CharField(max_length=100, verbose_name="O'qituvchi")
    price       = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name="Narxi (so'm)"
    )
    created_at  = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"
        ordering = ['-created_at']  # Yangi kurslar birinchi ko'rinadi

    def __str__(self):
        return self.title  # Admin panelda kurs nomi ko'rinadi

class Course(models.Model):
    title       = models.CharField(max_length=200)
    description = models.TextField()
    instructor  = models.CharField(max_length=100)
    price       = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    video       = models.FileField(upload_to='videos/', blank=True, null=True)  # ← yangi
    created_at  = models.DateTimeField(auto_now_add=True)


class Enrollment(models.Model):
    """
    ENROLLMENTS jadvali — Kursga yozilishlarni saqlaydi.

    Maydonlar:
        name        — Foydalanuvchi ismi
        email       — Elektron pochta
        course      — Qaysi kursga yozilgan (FK → Course)
        enrolled_at — Yozilgan vaqt (avtomatik)

    Cheklov:
        Bir email bir kursga faqat bir marta yozilishi mumkin.
    """
    name        = models.CharField(max_length=100, verbose_name="Ism")
    email       = models.EmailField(verbose_name="Email")
    course      = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,    # Kurs o'chsa, unga bog'liq yozilishlar ham o'chadi
        related_name='enrollments',  # course.enrollments.all() deb murojaat qilish mumkin
        verbose_name="Kurs"
    )
    enrolled_at = models.DateTimeField(auto_now_add=True, verbose_name="Yozilgan vaqt")

    class Meta:
        verbose_name = "Yozilish"
        verbose_name_plural = "Yozilishlar"
        # Bir odam bir kursga ikki marta yozila olmasin:
        unique_together = ('email', 'course')

    def __str__(self):
        return f"{self.name} → {self.course.title}"
