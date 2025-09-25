from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('view/<int:pk>/', views.view_document, name='view_document'),
    path('download/<int:pk>/', views.download_document, name='download_document'),
    path('generate/', views.generate_document_view, name='generate_document'),
    path('your-documents/', views.your_documents_view, name='your_documents'),
    path('profile/', views.update_profile, name='profile'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('delete/<int:pk>/', views.delete_document, name='delete_document'),
    path('documents/download_word/<int:pk>/', views.download_document_as_word, name='download_document_as_word'),
    
      
     
]
