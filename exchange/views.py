from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .models import Book, SwapRequest
from .forms import BookForm, SignUpForm

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("book_list")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})

@login_required
def book_list(request):
    books = Book.objects.exclude(owner=request.user)
    return render(request, "book_list.html", {"books": books})

@login_required
def my_books(request):
    books = Book.objects.filter(owner=request.user)
    return render(request, "my_books.html", {"books": books})

@login_required
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect("my_books")
    else:
        form = BookForm()
    return render(request, "add_book.html", {"form": form})

@login_required
def request_swap(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if book.owner != request.user:
        SwapRequest.objects.create(book=book, from_user=request.user, to_user=book.owner)
    return redirect("book_list")

@login_required
def requested_swaps(request):
    swaps = SwapRequest.objects.filter(to_user=request.user)
    return render(request, "requested_swaps.html", {"swaps": swaps})

def welcome(request):
    return render(request, 'welcome.html')
