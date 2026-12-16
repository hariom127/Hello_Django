from django.db import models

# Create your models here.

class IronManSuit(models.Model):

    SUIT_TYPES = [
        ('Mark I', 'Mark I'),
        ('Mark II', 'Mark II'),
        ('Mark III', 'Mark III'),
        ('Mark IV', 'Mark IV'),
        ('Mark V', 'Mark V'),
        ('Mark VI', 'Mark VI'),
        ('Mark VII', 'Mark VII'),
        ('Mark VIII', 'Mark VIII'),
        ('Mark IX', 'Mark IX'),
        ('Mark X', 'Mark X'),
    ]


    name = models.CharField(max_length=100)
    description = models.TextField()
    type = models.CharField(max_length=50, choices=SUIT_TYPES)
    image = models.ImageField(upload_to='ironman/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name