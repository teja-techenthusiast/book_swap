from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),   # homepage
    path('books/', views.book_list, name='book_list'),
    path("my-books/", views.my_books, name="my_books"),
    path("add-book/", views.add_book, name="add_book"),
    path("request-swap/<int:book_id>/", views.request_swap, name="request_swap"),
    path("requested-swaps/", views.requested_swaps, name="requested_swaps"),
    path("signup/", views.signup, name="signup"),   # signup route
]
