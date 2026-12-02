from django.urls import path
from api.accounts import views

app_name = 'api_accounts'

urlpatterns = [
    path('bank-accounts/list/', views.BankAccountListView.as_view(), name='bank-account-list'),
    path('bank-account/details/<slug:slug>/', views.BankAccountDetailView.as_view(), name='bank-account-details'),

    path('transaction/list/', views.TransactionCategoryListView.as_view(), name='transaction-category-list'),
    path('transaction-category/details/<slug:slug>/', views.TransactionCategoryDetailView.as_view(), name='transaction-category-details'),

    path('transactions/list/', views.TransactionListView.as_view(), name='transaction-list'),
    path('transaction/details/<slug:slug>/', views.TransactionDetailView.as_view(), name='transaction-details'),
]