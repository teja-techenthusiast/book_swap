from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, SwapRequest
from .forms import BookForm, SwapRequestForm

def home(request):
    books = Book.objects.all().order_by('-listed_at')
    return render(request, 'exchange/home.html', {'books': books})

def add_book(request):
    form = BookForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'exchange/add_book.html', {'form': form})

def request_swap(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    form = SwapRequestForm(request.POST or None)
    if form.is_valid():
        swap = form.save(commit=False)
        swap.book = book
        swap.save()
        return redirect('home')
    return render(request, 'exchange/request_swap.html', {'form': form, 'book': book})
