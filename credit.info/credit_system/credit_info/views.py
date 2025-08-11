from django.http import httpResponse
import http
from .models import CreditInfo

def get_credit_info(request):
    if request.method == 'GET':
        try:
            user_id = request.POST.get('User ID')
            
            if user_id == '12345':
                response_data = {
                    'credit_limit': '1000',
                    'account_balance': '500'
                     }
            else:
                response_data = {'error': 'User not found'}
            
            return httpResponse(response_data)
        
        except Exception as e:
            return httpResponse({'error': str(e)}, status=400)
    
    return httpResponse({'error': 'Invalid request method'}, status=405)        

