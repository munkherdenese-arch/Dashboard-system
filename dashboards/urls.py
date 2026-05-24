from django.urls import path
from django.shortcuts import redirect
from django.contrib.auth import views as auth_views
from . import views

def root_redirect(request):
    if request.user.is_authenticated:
        return redirect('home')
    return redirect('login')

urlpatterns = [
    path('', root_redirect),

    # Authentication - registration/ хавтас доторх файлыг харна
    path('login/', auth_views.LoginView.as_view(
        template_name='registration/login.html',
        redirect_authenticated_user=True
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    path('signup/', views.signup_view, name='signup'),

    # Dashboards
    path('home/', views.home, name='home'),
    path('upload/<int:category_id>/', views.upload_file, name='upload_file'),
    path('reports/', views.report_list, name='report_list'),
    path('report/view/<int:report_id>/', views.view_report, name='view_report'),
    path('preview/<int:category_id>/', views.preview_template, name='preview_template'),

    # Settings
    path('settings/', views.settings_page, name='settings_page'),
    path('settings/add/', views.add_category, name='add_category'),
    path('settings/delete/<int:category_id>/', views.delete_category, name='delete_category'),
]