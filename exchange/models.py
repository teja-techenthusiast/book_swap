from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    cover = models.ImageField(upload_to="book_covers/", blank=True, null=True)

    def __str__(self):
        return self.title

class SwapRequest(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="swap_requests")
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sent_swaps")
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="received_swaps")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[("pending", "Pending"), ("accepted", "Accepted"), ("rejected", "Rejected")], default="pending")

    def __str__(self):
        return f"{self.from_user} → {self.to_user} ({self.status})"
