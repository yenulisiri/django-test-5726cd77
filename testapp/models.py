from django.db import models
from django.contrib.auth.models import User


class Calculation(models.Model):
    """
    Represents a single calculation operation.
    """
    num1 = models.FloatField(verbose_name="First Number")
    num2 = models.FloatField(verbose_name="Second Number")
    operation = models.CharField(
        max_length=10,
        choices=[
            ('add', 'Addition'),
            ('subtract', 'Subtraction'),
            ('multiply', 'Multiplication'),
            ('divide', 'Division')
        ],
        verbose_name="Operation Type"
    )
    result = models.FloatField(blank=True, null=True, verbose_name="Result")
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Timestamp")

    def __str__(self):
        return f"{self.num1} {self.operation} {self.num2} = {self.result}"

    def save(self, *args, **kwargs):
        """
        Overrides the save method to perform the calculation and store the result.
        """
        if self.operation == 'add':
            self.result = self.num1 + self.num2
        elif self.operation == 'subtract':
            self.result = self.num1 - self.num2
        elif self.operation == 'multiply':
            self.result = self.num1 * self.num2
        elif self.operation == 'divide':
            if self.num2 == 0:
                raise ValueError("Cannot divide by zero.")  # Handle division by zero
            self.result = self.num1 / self.num2
        else:
            raise ValueError("Invalid operation type.")

        super().save(*args, **kwargs)