from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation_data = {
            'num1': 10.5,
            'num2': 5.2,
            'operation': 'add',
        }
        self.calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='add',
        )

    def test_serializer_valid_data(self):
        """Test serializer with valid data."""
        serializer = CalculationSerializer(data=self.calculation_data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['num1'], 10.5)
        self.assertEqual(serializer.validated_data['num2'], 5.2)
        self.assertEqual(serializer.validated_data['operation'], 'add')

    def test_serializer_invalid_data(self):
        """Test serializer with invalid data (non-numeric input)."""
        invalid_data = {
            'num1': 'invalid',
            'num2': 5.0,
            'operation': 'add',
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

    def test_serializer_create(self):
        """Test serializer create method with valid data."""
        serializer = CalculationSerializer(data={
            'num1': 7.0,
            'num2': 3.0,
            'operation': 'subtract'
        })
        serializer.is_valid(raise_exception=True)
        calculation = serializer.save()

        self.assertEqual(calculation.num1, 7.0)
        self.assertEqual(calculation.num2, 3.0)
        self.assertEqual(calculation.operation, 'subtract')
        self.assertEqual(calculation.result, 4.0)

    def test_serializer_update(self):
        """Test serializer update method."""
        serializer = CalculationSerializer(self.calculation, data={
            'num1': 15.0,
            'num2': 2.0,
            'operation': 'multiply'
        })
        serializer.is_valid(raise_exception=True)
        updated_calculation = serializer.save()

        self.assertEqual(updated_calculation.num1, 15.0)
        self.assertEqual(updated_calculation.num2, 2.0)
        self.assertEqual(updated_calculation.operation, 'multiply')
        self.assertEqual(updated_calculation.result, 30.0)