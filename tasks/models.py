from django.db import models
from django.utils.text import slugify
from django.utils import timezone
from django.core.exceptions import ValidationError
import random
from PIL import Image


class BlogPost(models.Model):
    title = models.CharField(max_length=64)
    content = models.TextField()
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)


class Product(models.Model):
    name = models.CharField(max_length=64)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percent = models.PositiveIntegerField()
    discount_price = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        editable=False
    )

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        discount_amount = self.price * self.discount_percent / 100
        self.discount_price = self.price - discount_amount

        if self.pk:
            old = Product.objects.get(pk=self.pk)
            if self.price < old.price:
                raise ValidationError("Price reduction is not allowed!")
        old_price = None

        if self.pk:
            old_instance = Product.objects.get(pk=self.pk)
            old_price = old_instance.price

        super().save(*args, **kwargs)

        if not is_new:
            ProductLog.objects.create(
                product=self,
                old_price=old_price,
                new_price=self.price
            )

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=64)
    content = models.TextField()
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.is_published and not self.published_at:
            self.published_at = timezone.now()
            
        super().save(*args, **kwargs)


class Order(models.Model):
    customer_name = models.CharField(max_length=64)
    order_number = models.CharField(max_length=20, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.order_number:
            count = Order.objects.count() + 1
            self.order_number = f"ORD-{count:04d}"

        super().save(*args, **kwargs)


class UserProfile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    profile_code = models.CharField(max_length=15, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.profile_code:
            random_number = random.randint(1000, 9999)
            self.profile_code = f"USER-{random_number}"

        super().save(*args, **kwargs)


class Document(models.Model):
    title = models.CharField(max_length=64)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.deleted_at and self.is_deleted:
            self.deleted_at = timezone.now()

        super().save(*args, **kwargs)


class Course(models.Model):
    title = models.CharField(max_length=64)
    instructor = models.CharField(max_length=64)

    def save(self, *args, **kwargs):
        duplicate = Course.objects.filter(
            title__iexact=self.title,
            instructor__iexact=self.instructor
        ).exclude(pk=self.pk).exists()

        if duplicate:
            raise ValidationError("Duplicate course for this instructor")

        super().save(*args, **kwargs)


class Profile(models.Model):
    user = models.OneToOneField(
        'auth.User', 
        on_delete=models.CASCADE
    )
    avatar = models.ImageField(upload_to='avatars/')

    def save(self, *args, **kwargs):

        super().save(*args, **kwargs)

        img = Image.open(self.avatar.path)
        if img.width > 300 or img.height > 300:
            size = (300, 300)
            img.thumbnail(size)
            img.save(self.avatar.path)


class ProductLog(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    old_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    new_price = models.DecimalField(max_digits=10, decimal_places=2)
    changed_at = models.DateTimeField(auto_now_add=True)
