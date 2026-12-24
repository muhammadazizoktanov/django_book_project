from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='books')
    title = models.CharField(max_length=200, verbose_name="Kitob nomi")
    author = models.CharField(max_length=150, verbose_name="Muallif")
    published_year = models.IntegerField(verbose_name="Nashr yili")
    description = models.TextField(blank=True, null=True, verbose_name="Qisqacha mazmuni")
    is_read = models.BooleanField(default=False, verbose_name="O'qilganmi?")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at'] # Yangi qo'shilganlar tepada

    def __str__(self):
        return f"{self.title} - {self.author}"