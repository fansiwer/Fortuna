from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_ADMIN = 'admin'
    ROLE_USER = 'user'
    ROLE_CHOICES = [
        (ROLE_ADMIN, 'Адмін'),
        (ROLE_USER, 'Користувач'),
    ]

    role = models.CharField('Роль', max_length=10, choices=ROLE_CHOICES, default=ROLE_USER)

    class Meta:
        verbose_name = 'Користувач'
        verbose_name_plural = 'Користувачі'

    def __str__(self):
        return f'{self.username} ({self.get_role_display()})'


class Region(models.Model):
    name = models.CharField('Назва регіону', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Регіон'
        verbose_name_plural = 'Регіони'

    def __str__(self):
        return self.name


class Department(models.Model):
    name = models.CharField('Назва підрозділу', max_length=100)
    parent = models.ForeignKey(
        'self',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='children',
        verbose_name='Батьківський підрозділ',
    )

    class Meta:
        verbose_name = 'Підрозділ'
        verbose_name_plural = 'Підрозділи'

    def __str__(self):
        return self.name


class TradePoint(models.Model):
    code = models.CharField('Код об’єкта', max_length=50, unique=True)
    mall = models.CharField('ТРЦ / Назва', max_length=150, blank=True)
    address = models.CharField('Адреса', max_length=255)
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name='trade_points',
        verbose_name='Підрозділ',
    )
    region = models.ForeignKey(
        Region,
        on_delete=models.PROTECT,
        related_name='trade_points',
        verbose_name='Регіон',
    )
    is_active = models.BooleanField('Активний', default=True)
    latitude = models.FloatField('Широта', null=True, blank=True)
    longitude = models.FloatField('Довгота', null=True, blank=True)

    class Meta:
        verbose_name = 'Торговий об’єкт'
        verbose_name_plural = 'Торгові об’єкти'

    def __str__(self):
        return f'{self.code} — {self.address}'