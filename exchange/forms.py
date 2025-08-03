from django import forms
from .models import Book, SwapRequest

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'condition', 'photo', 'owner']

class SwapRequestForm(forms.ModelForm):
    class Meta:
        model = SwapRequest
        fields = ['requester_name', 'message']
