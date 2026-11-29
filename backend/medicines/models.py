from django.db import models
from django.conf import settings


class Medicine(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=200)
    manufacturer = models.CharField(max_length=200, blank=True)
    batch_number = models.CharField(max_length=100)
    barcode = models.CharField(max_length=100, blank=True)

    manufacturing_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField()

    quantity = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name