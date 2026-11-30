from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.user.username


class Book(models.Model):

    STATUS = [
        ('Available', 'Available'),
        ('Borrowed', 'Borrowed'),
        ('Swapped', 'Swapped'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13)
    edition = models.PositiveIntegerField(default=1)
    copies = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS, default='Available')
    description = models.TextField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class BorrowRequest(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    requester = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    date_requested = models.DateTimeField(auto_now_add=True)