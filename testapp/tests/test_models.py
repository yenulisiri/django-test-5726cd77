from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='add',
        )
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.7)

    def test_calculation_str_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='add',
        )
        self.assertEqual(str(calculation), "10.5 add 5.2 = 15.7")

    def test_calculation_division_by_zero(self):
        """Test that division by zero raises a ValueError."""
        with self.assertRaises(ValueError) as context:
            Calculation.objects.create(
                num1=10.0,
                num2=0.0,
                operation='divide'
            )
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_calculation_invalid_operation(self):
        """Test that an invalid operation raises a ValueError."""
        with self.assertRaises(ValueError) as context:
            Calculation.objects.create(
                num1=10.0,
                num2=5.0,
                operation='invalid'
            )
        self.assertEqual(str(context.exception), "Invalid operation type.")

    def test_calculation_save_addition(self):
        """Test the save method for addition."""
        calculation = Calculation(num1=5.0, num2=3.0, operation='add')
        calculation.save()
        self.assertEqual(calculation.result, 8.0)

    def test_calculation_save_subtraction(self):
        """Test the save method for subtraction."""
        calculation = Calculation(num1=5.0, num2=3.0, operation='subtract')
        calculation.save()
        self.assertEqual(calculation.result, 2.0)

    def test_calculation_save_multiplication(self):
        """Test the save method for multiplication."""
        calculation = Calculation(num1=5.0, num2=3.0, operation='multiply')
        calculation.save()
        self.assertEqual(calculation.result, 15.0)

    def test_calculation_save_division(self):
        """Test the save method for division."""
        calculation = Calculation(num1=15.0, num2=3.0, operation='divide')
        calculation.save()
        self.assertEqual(calculation.result, 5.0)