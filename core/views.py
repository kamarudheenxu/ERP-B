from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def api_endpoints(request):
    BASE_URL = "http://localhost:8000/api"

    MODULES = [
        {
            "name": "Authentication",
            "endpoints": [
                {"method": "POST", "path": "/auth/login/", "description": "Obtain access and refresh tokens"},
            ],
        },
        {
            "name": "Bank Accounts",
            "endpoints": [
                {"method": "GET", "path": "/accounts/bank-accounts/list/", "description": "List Bank Accounts"},
                {"method": "POST", "path": "/accounts/bank-accounts/list/", "description": "Create Bank Account"},
                {"method": "GET", "path": "/accounts/bank-account/details/{slug}/", "description": "Retrive Bank Account"},
                {"method": "PATCH", "path": "/accounts/bank-account/details/{slug}/", "description": "Update Bank Account"},
                {"method": "DELETE", "path": "/accounts/bank-account/details/{slug}/", "description": "Delete Bank Account"},
            ],
        },
        {
            "name": "Transaction Categories",
            "endpoints": [
                {"method": "GET", "path": "/accounts/transaction-categories/list/", "description": "List Transaction Categories"},
                {"method": "POST", "path": "/accounts/transaction-categories/list/", "description": "Create Transaction Category"},
                {"method": "GET", "path": "/accounts/transaction-category/details/{slug}/", "description": "Retrive Transaction Category"},
                {"method": "PATCH", "path": "/accounts/transaction-category/details/{slug}/", "description": "Update Transaction Category"},
                {"method": "DELETE", "path": "/accounts/transaction-category/details/{slug}/", "description": "Delete Transaction Category"},
            ],
        },
        {
            "name": "Transactions",
            "endpoints": [
                {"method": "GET", "path": "/accounts/transactions/list/", "description": "List Transactions"},
                {"method": "POST", "path": "/accounts/transactions/list/", "description": "Create Transaction"},
                {"method": "GET", "path": "/accounts/transaction/details/{slug}/", "description": "Retrive Transaction"},
                {"method": "PATCH", "path": "/accounts/transaction/details/{slug}/", "description": "Update Transaction"},
                {"method": "DELETE", "path": "/accounts/transaction/details/{slug}/", "description": "Delete Transaction"},
            ],
        },
    ]
    
    return render(request, 'api-endpoints.html', {"base_url": BASE_URL, "modules": MODULES})