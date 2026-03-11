from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Category, Product, Additional, ProductImage, Comment

admin.site.site_header = "BurgerHouse"
admin.site.site_title = "BurgerHouse"
admin.site.index_title = "Admin Sahifasi"
admin.site.login_template = "admin/login.html"

class ProductImageInline(admin.StackedInline):
    model = ProductImage
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'preparation_time', 'category', 'get_image')
    list_editable = ('category',)
    list_filter = ('category',)
    list_display_links = ('name',)
    search_fields = ('name', 'description', 'category__name')
    inlines = [ProductImageInline]
    prepopulated_fields = {'slug': ('name',)}

    def get_image(self, obj):
        img = obj.images.first()
        if img:
            return mark_safe(f'<img src="{img.image.url}" style="width: 100px;">')
        return "-"

admin.site.register([Category, Additional, Comment])