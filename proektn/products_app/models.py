from django.db import models

MAX_LENGTH = 255


class Category(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Brand(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    country = models.CharField(max_length = MAX_LENGTH, null = True, blank = True, verbose_name = "Страна")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")
    logo = models.ImageField(upload_to='brands/%Y/%m/%d', null = True, blank = True, verbose_name = "Логотип")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Бренд"
        verbose_name_plural = "Бренды"


class Collection(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Коллекция"
        verbose_name_plural = "Коллекции"


class Size(models.Model):
    eu_size = models.PositiveIntegerField(verbose_name = "Размер (EU)")
    us_size = models.FloatField(null = True, blank = True, verbose_name = "Размер (US)")
    length_cm = models.FloatField(null = True, blank = True, verbose_name = "Длина стопы (см)")

    def __str__(self):
        return f"EU {self.eu_size}"

    class Meta:
        verbose_name = "Размер"
        verbose_name_plural = "Размеры"
        ordering = ['eu_size']


class Sneakers(models.Model):
    name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Наименование")
    description = models.TextField(null = True, blank = True, verbose_name = "Описание")
    price = models.FloatField(verbose_name = "Цена")
    color = models.CharField(max_length = MAX_LENGTH, verbose_name = "Цвет")
    photo = models.ImageField(upload_to='image/%Y/%m/%d', null = True, blank = True, verbose_name = "Изображение")
    create_date = models.DateTimeField(auto_now_add = True, verbose_name = "Дата добавления на сайт")
    is_exists = models.BooleanField(default = True, verbose_name = "Доступность к заказу")

    size = models.ForeignKey(Size, on_delete = models.PROTECT, null = True, blank = True, verbose_name = 'Размер')
    category = models.ForeignKey(Category, on_delete = models.PROTECT, verbose_name = 'Категория')
    brand = models.ForeignKey(Brand, on_delete = models.PROTECT, verbose_name = 'Бренд')
    collection = models.ManyToManyField(Collection, blank = True, verbose_name = 'Коллекция')

    def __str__(self):
        return f"{self.name} ({self.price} руб.)"

    class Meta:
        verbose_name = "Кроссовки"
        verbose_name_plural = "Кроссовки"


class SneakerImage(models.Model):
    sneakers = models.ForeignKey(Sneakers, on_delete = models.CASCADE, related_name = 'images', verbose_name = 'Кроссовки')
    image = models.ImageField(upload_to = 'image/%Y/%m/%d', verbose_name = "Фотография")
    is_main = models.BooleanField(default = False, verbose_name = "Главное фото")

    def __str__(self):
        return f"Фото для {self.sneakers.name}"

    class Meta:
        verbose_name = "Фотография кроссовок"
        verbose_name_plural = "Фотографии кроссовок"


class Customer(models.Model):
    first_name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Имя")
    last_name = models.CharField(max_length = MAX_LENGTH, verbose_name = "Фамилия")
    email = models.EmailField(verbose_name = "E-mail")
    phone = models.CharField(max_length = 20, null = True, blank = True, verbose_name = "Телефон")
    address = models.CharField(max_length = MAX_LENGTH, null = True, blank = True, verbose_name = "Адрес")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Покупатель"
        verbose_name_plural = "Покупатели"


class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('paid', 'Оплачен'),
        ('shipped', 'Отправлен'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменён'),
    ]
    customer = models.ForeignKey(Customer, on_delete = models.PROTECT, verbose_name = 'Покупатель')
    order_date = models.DateTimeField(auto_now_add = True, verbose_name = "Дата заказа")
    status = models.CharField(max_length = 20, choices = STATUS_CHOICES, default = 'new', verbose_name = "Статус")

    def __str__(self):
        return f"Заказ №{self.pk}"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete = models.CASCADE, related_name = 'items', verbose_name = 'Заказ')
    sneakers = models.ForeignKey(Sneakers, on_delete = models.PROTECT, verbose_name = 'Кроссовки')
    size = models.ForeignKey(Size, on_delete = models.PROTECT, verbose_name = 'Размер')
    quantity = models.PositiveIntegerField(default = 1, verbose_name = "Количество")
    price = models.FloatField(verbose_name = "Цена")

    def __str__(self):
        return f"{self.sneakers.name} x{self.quantity}"

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"
