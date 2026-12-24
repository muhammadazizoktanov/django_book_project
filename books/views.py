from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Book
from .forms import BookForm

# Ro'yxatdan o'tish (Register)
def register_view(request):
    if request.user.is_authenticated:
        return redirect('book_list')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Avtomatik sessiya ochish
            messages.success(request, "Muvaffaqiyatli ro'yxatdan o'tdingiz!")
            return redirect('book_list')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})

# Tizimga kirish (Login)
def login_view(request):
    if request.user.is_authenticated:
        return redirect('book_list')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user) # Sessiya yaratiladi
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            return redirect('book_list')
        else:
            messages.error(request, "Login yoki parol xato!")
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})

# Tizimdan chiqish (Logout)
def logout_view(request):
    logout(request) # Sessiya o'chiriladi
    messages.info(request, "Tizimdan chiqdingiz.")
    return redirect('login')
# READ (Ro'yxatni ko'rish)
@login_required
def book_list(request):
    # Faqat shu foydalanuvchiga tegishli kitoblar
    books = Book.objects.filter(owner=request.user)
    return render(request, 'books/book_list.html', {'books': books})

# READ (Batafsil ko'rish)
@login_required
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    return render(request, 'books/book_detail.html', {'book': book})

# CREATE (Yangi kitob qo'shish)
@login_required
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False) # Bazaga saqlamay turamiz
            book.owner = request.user      # Egasini biriktiramiz
            book.save()                    # Endi saqlaymiz
            messages.success(request, "Kitob muvaffaqiyatli qo'shildi!")
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'books/book_form.html', {'form': form, 'title': "Yangi kitob qo'shish"})

# UPDATE (Tahrirlash)
@login_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Kitob ma'lumotlari yangilandi!")
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'books/book_form.html', {'form': form, 'title': "Kitobni tahrirlash"})

# DELETE (O'chirish)
@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)
    if request.method == 'POST':
        book.delete()
        messages.warning(request, "Kitob o'chirildi.")
        return redirect('book_list')
    return render(request, 'books/book_confirm_delete.html', {'book': book})