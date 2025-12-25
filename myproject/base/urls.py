from django.urls import path
from .import views

urlpatterns = [
   
    path('',views.create_form,name='create_form'),
    path('read_form/',views.read_form,name='read_form'),
    path('update_form/<int:sid>',views.update_form,name='update_form'),
    path('delete_form/<int:sid>',views.delete_form,name='delete_form'),
    path('create_category/', views.create_category, name='create_category'),
    path('deleted-history/', views.deleted_history, name='deleted_history'),
    path('category_list/', views.category_list, name='category_list'),
]
