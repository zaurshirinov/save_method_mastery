from django.contrib import admin
from django.utils.html import format_html

from .models import (
    BlogPost, 
    Product, 
    Article, 
    Order, 
    UserProfile,
    Document,
    Course,
    Profile,
    ProductLog,
)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "slug")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "content")
    ordering = ("title",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "discount_percent", "discount_price")
    search_fields = ("name",)
    list_filter = ("discount_percent",)
    ordering = ("price",)
    readonly_fields = ("discount_price",)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "published_at")
    list_filter = ("is_published",)
    search_fields = ("title", "content")
    ordering = ("-published_at",)
    readonly_fields = ("published_at",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "order_number")
    search_fields = ("customer_name", "order_number")
    ordering = ("order_number",)
    readonly_fields = ("order_number",)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "profile_code")
    search_fields = ("user__username", "user__email", "profile_code")
    ordering = ("user",)
    readonly_fields = ("profile_code",)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "is_deleted", "deleted_at")
    list_filter = ("is_deleted",)
    search_fields = ("title",)
    ordering = ("-deleted_at",)
    readonly_fields = ("deleted_at",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "instructor")
    list_filter = ("instructor",)
    search_fields = ("title", "instructor")
    ordering = ("title",)
    # readonly_fields = ("instructor",)
    

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "avatar")
    search_fields = ("user__username", "user__email")
    readonly_fields = ("avatar_preview",)

    def avatar_preview(self, obj):
        if obj.avatar:
            return format_html(
                '<img src="{}" width="100" height="100" style="object-fit:cover;" />',
                obj.avatar.url
            )
        return "No image"

    avatar_preview.short_description = "Avatar Preview"


# ProductLog admin
@admin.register(ProductLog)
class ProductLogAdmin(admin.ModelAdmin):
    list_display = ("product_name", "old_price", "new_price", "changed_at")
    ordering = ("-changed_at",)
    readonly_fields = ("changed_at",)
    search_fields = ("product_name",)

    def product_name(self, obj):
        return obj.product.name
    product_name.short_description = "Product"