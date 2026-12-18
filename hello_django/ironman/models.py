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
    colour = models.TextField(default='Red', max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class Review(models.Model):
    IronManSuit = models.ForeignKey(IronManSuit, on_delete=models.CASCADE, related_name='reviews')
    reviewer_name = models.CharField(max_length=100)
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reviewer_name} - {self.rating}"

# Many to Many relationship between IronManSuit and Weapon
class Weapon(models.Model):

    IronManSuit = models.ManyToManyField(IronManSuit, related_name='weapons')

    name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# One to One relationship between IronManSuit and Certificate
class Certificate(models.Model):
    IronManSuit = models.OneToOneField(IronManSuit, on_delete=models.CASCADE, related_name='certificate')
    name = models.CharField(max_length=100)
    description = models.TextField()
    certificate_number = models.CharField(max_length=100)
    issue_date = models.DateTimeField()
    expiry_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Certificate for {self.IronManSuit.name}"