from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation1 = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='add',
        )
        self.calculation2 = Calculation.objects.create(
            num1=7.0,
            num2=3.0,
            operation='subtract',
        )

    def test_api_root(self):
        """Test the api_root view."""
        url = reverse('api_root')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('calculations', response.data)

    def test_calculation_list_get(self):
        """Test GET request to CalculationList view."""
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)  # Two calculations created in setUp

    def test_calculation_list_post_valid(self):
        """Test POST request to CalculationList view with valid data."""
        url = reverse('calculation-list')
        data = {
            'num1': 20.0,
            'num2': 10.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 3)  # One more calculation created
        self.assertEqual(Calculation.objects.last().result, 2.0)

    def test_calculation_list_post_invalid_valueerror(self):
        """Test POST request with invalid data (division by zero)."""
        url = reverse('calculation-list')
        data = {
            'num1': 20.0,
            'num2': 0.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_calculation_list_post_invalid_data(self):
        """Test POST request with invalid data (missing num2)."""
        url = reverse('calculation-list')
        data = {
            'num1': 20.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("num2", response.data)

    def test_calculation_detail_get_valid(self):
        """Test GET request to CalculationDetail view with valid pk."""
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.5)

    def test_calculation_detail_get_invalid(self):
        """Test GET request to CalculationDetail view with invalid pk."""
        url = reverse('calculation-detail', args=[999])  # Non-existent pk
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_put_valid(self):
        """Test PUT request to CalculationDetail view with valid data."""
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        data = {
            'num1': 30.0,
            'num2': 5.0,
            'operation': 'divide'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Calculation.objects.get(pk=self.calculation1.pk).result, 6.0)

    def test_calculation_detail_put_invalid_valueerror(self):
        """Test PUT request with invalid data (division by zero)."""
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        data = {
            'num1': 30.0,
            'num2': 0.0,
            'operation': 'divide'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_calculation_detail_put_invalid_data(self):
        """Test PUT request with invalid data (missing operation)."""
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        data = {
            'num1': 30.0,
            'num2': 5.0,
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("operation", response.data)

    def test_calculation_detail_delete_valid(self):
        """Test DELETE request to CalculationDetail view with valid pk."""
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 1)  # One calculation left

    def test_calculation_detail_delete_invalid(self):
        """Test DELETE request to CalculationDetail view with invalid pk."""
        url = reverse('calculation-detail', args=[999])  # Non-existent pk
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_addition_positive_floats(self): #P-ADD-001, SUB-FR-P-001, MULT-FR-001, TC-FR-DIV-P-001
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 15.7)

        data = {'num1': 10.5, 'num2': 3.2, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.3)

        data = {'num1': 2.5, 'num2': 3.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.5)

        data = {'num1': 10.0, 'num2': 2.5, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 4.0)

    def test_addition_negative_and_zero(self): #P-ADD-002, SUB-FR-P-002, MULT-FR-002, TC-FR-DIV-P-002
        url = reverse('calculation-list')
        data = {'num1': -7.5, 'num2': 0.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -7.5)

        data = {'num1': -5.0, 'num2': 0.0, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.0)

        data = {'num1': -10.75, 'num2': 0.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 0.0)

        data = {'num1': 1.0, 'num2': 0.0000000000000001, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10000000000000000.0)

    def test_reject_non_numeric_input(self): #N-ADD-001, SUB-FR-N-002, MULT-FR-003, TC-FR-DIV-N-002
        url = reverse('calculation-list')
        data = {'num1': 'invalid', 'num2': 5.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

        data = {'num1': 5.5, 'num2': "abc", 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

        data = {'num1': "abc", 'num2': 5.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

        data = {'num1': "invalid_number", 'num2': 2.5, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_reject_missing_parameters(self): #N-ADD-002, SUB-FR-N-001, MULT-FR-004, TC-FR-DIV-N-001
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

        data = {'num1': 10.0, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

        data = {'num1': 15.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

        data = {'num1': 5.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)