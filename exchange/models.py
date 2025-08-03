from django.db import models
from django.utils import timezone

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    condition = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='book_photos/', blank=True)
    listed_at = models.DateTimeField(default=timezone.now)
    owner = models.CharField(max_length=100)  # Can replace with ForeignKey to User

    def __str__(self):
        return self.title

class SwapRequest(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    requester_name = models.CharField(max_length=100)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=[('pending', 'Pending'), ('accepted', 'Accepted'), ('declined', 'Declined')], default='pending')
    requested_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.requester_name} requests {self.book.title}"
