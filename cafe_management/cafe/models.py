from django.db import models


class Category(models.Model):

    category_name = models.CharField(max_length=50)

    def __str__(self):
        return self.category_name


class CafeItem(models.Model):

    item_name = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.item_namew