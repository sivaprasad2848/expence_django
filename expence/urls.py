
#from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
   
    path('',views.expence,name='expences'),
    path('expence_entry/',views.expence_entry,name='expence_entry'),
    path('expence_delete/<int:id>',views.expense_delete,name='expence_delete'),
    path('expence_edit/<int:id>',views.expense_edit,name='expence_edit'),
    path('expence_update/',views.expence_update,name='expence_update'),
]
