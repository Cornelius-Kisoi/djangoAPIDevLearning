from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

# Create your models here.
class User(AbstractUser):
    phone = models.CharField(max_length=25, null=True, blank=True)

    # Override the m2m fields to avoid reverse accessor name clash
    groups = models.ManyToManyField(
        Group,
        related_name='accounts_users',
        related_query_name='accounts_user',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='accounts_user_permissions',
        related_query_name='accounts_user_permission',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )