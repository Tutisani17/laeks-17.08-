from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)
    published_year = models.IntegerField()
    is_available = models.BooleanField(default=True)
    genre = models.CharField(
        max_length=30,
        choices=[
            ('fantasy', 'Fantasy'),
            ('sci-fi', 'Science Fiction'),
            ('mystery', 'Mystery'),
            ('horror', 'Horror'),
            ('non-fiction', 'Non-Fiction'),
        ]
    )

    def __str__(self):
        return self.title