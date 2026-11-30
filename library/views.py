from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.core.paginator import Paginator
from .models import Book, Profile, BorrowRequest
from .forms import RegisterForm, BookForm, ProfileForm, BorrowForm


def home(request):
    books = Book.objects.all().order_by('-date_added')
    paginator = Paginator(books, 6)
    page = request.GET.get('page')
    books = paginator.get_page(page)

    return render(request, 'books.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'detail.html', {'book': book})


@login_required
def add_book(request):
    form = BookForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        book = form.save(commit=False)
        book.owner = request.user
        book.save()
        messages.success(request, 'Book added successfully!')
        return redirect('home')

    return render(request, 'book_form.html', {'form': form})


@login_required
def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    form = BookForm(request.POST or None, instance=book)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Book updated successfully!')
        return redirect('detail', pk=book.pk)

    return render(request, 'book_form.html', {'form': form})


@login_required
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)

    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted!')
        return redirect('home')

    return render(request, 'delete.html', {'book': book})


def signup(request):
    form = RegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.save()
        Profile.objects.create(user=user)
        login(request, user)
        return redirect('home')

    return render(request, 'signup.html', {'form': form})


def user_login(request):
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect('home')

    return render(request, 'login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile updated!')
        return redirect('profile')

    return render(request, 'profile.html', {'form': form, 'profile': profile})


@login_required
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if book.owner == request.user:
        messages.error(request, "You cannot request your own book.")
        return redirect('detail', pk=pk)

    form = BorrowForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        borrow = form.save(commit=False)
        borrow.book = book
        borrow.requester = request.user
        borrow.save()
        messages.success(request, 'Request submitted successfully!')
        return redirect('detail', pk=pk)

    return render(request, 'borrow.html', {'form': form, 'book': book})