from django.contrib import admin
from .models import IronManSuit, Review, Weapon, Certificate


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1


class WeaponInline(admin.TabularInline):
    model = Weapon.IronManSuit.through
    extra = 1

class CertificateInline(admin.TabularInline):
    model = Certificate
    extra = 1


class IronManSuitAdmin(admin.ModelAdmin):
    inlines = [ReviewInline, WeaponInline, CertificateInline]
    list_display = ('name', 'type', 'colour', 'created_at')
    search_fields = ('name', 'type', 'colour')
    list_filter = ('type', 'colour', 'created_at')

class ReviewAdmin(admin.ModelAdmin):
    list_display = ('reviewer_name', 'rating', 'IronManSuit', 'created_at')
    search_fields = ('reviewer_name', 'IronManSuit__name')
    list_filter = ('rating', 'created_at')

class WeaponAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    search_fields = ('name', 'description')
    list_filter = ('created_at',)
    filter_horizontal = ('IronManSuit',)

class CertificateAdmin(admin.ModelAdmin):
    list_display = ('name', 'IronManSuit', 'certificate_number', 'issue_date', 'expiry_date')
    search_fields = ('name', 'IronManSuit__name', 'certificate_number')
    list_filter = ('issue_date', 'expiry_date')

# Register your models here.
admin.site.register(IronManSuit, IronManSuitAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(Weapon, WeaponAdmin)
admin.site.register(Certificate, CertificateAdmin)