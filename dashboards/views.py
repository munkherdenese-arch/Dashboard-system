import pandas as pd
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import DashboardType, DashboardData
from .utils import process_excel_to_json
from .forms import MongolSignUpForm

# --- ХЭРЭГЛЭГЧИЙН ХЭСЭГ (AUTHENTICATION) ---

def signup_view(request):
    """Шинээр хэрэглэгч бүртгэх"""
    if request.method == 'POST':
        form = MongolSignUpForm(request.POST) 
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Бүртгэл амжилттай боллоо. Тавтай морилно уу!")
            return redirect('home')
        else:
            messages.error(request, "Бүртгэл амжилтгүй боллоо. Мэдээллээ шалгана уу.")
    else:
        form = MongolSignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

# --- ҮНДСЭН ФУНКЦҮҮД (DASHBOARDS) ---

@login_required
def home(request):
    """Үндсэн нүүр хуудас"""
    categories = DashboardType.objects.all()
    return render(request, 'dashboards/home.html', {'categories': categories})

@login_required
def upload_file(request, category_id):
    """Файл оруулах (Хэрэглэгчтэй холбож хадгалах)"""
    category = get_object_or_404(DashboardType, id=category_id)

    if request.method == 'POST':
        excel_file = request.FILES.get('file')

        if not excel_file:
            messages.error(request, "Файл сонгоогүй байна.")
            return redirect('upload_file', category_id=category.id)

        data = process_excel_to_json(excel_file)

        if not data:
            messages.error(request, "Файлыг уншихад алдаа гарлаа.")
            return redirect('upload_file', category_id=category.id)

        # DB-д хадгалахдаа 'user' талбарыг заавал онооно
        DashboardData.objects.create(
            user=request.user, # Энэ хэсэг шинээр нэмэгдсэн
            category=category,
            json_data=data
        )

        messages.success(request, f"{category.name} амжилттай хадгалагдлаа.")
        return redirect('report_list')

    return render(request, 'dashboards/upload.html', {'category': category})

@login_required
def report_list(request):
    """Тайлангийн жагсаалт (Зөвхөн өөрийнхөө оруулсан тайланг харна)"""
    # .all() биш .filter(user=request.user) ашиглана
    reports = DashboardData.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'dashboards/report_list.html', {'reports': reports})

@login_required
def view_report(request, report_id):
    """Тайлан харах (Бусдын тайланг харахаас сэргийлсэн)"""
    # filter дотор user=request.user байгаа тул аюулгүй
    report = get_object_or_404(DashboardData, id=report_id, user=request.user)
    category = report.category

    if "Хүний нөөц" in category.name:
        template_name = 'dashboards/hr_dashboard.html'
    elif "Санхүү" in category.name:
        template_name = 'dashboards/finance_dashboard.html'
    else:
        template_name = 'dashboards/dashboard.html'

    return render(request, template_name, {
        'category': category.name,
        'category_obj': category,
        'data': report.json_data
    })

@login_required
def preview_template(request, category_id):
    """Загвар урьдчилан харах (Preview)"""
    category = get_object_or_404(DashboardType, id=category_id)

    if "Санхүү" in category.name:
        dummy_data = [{"Огноо": "2026-04-01", "Төрөл": "Зарлага", "Дүн": "1,200,000"}]
        template_name = 'dashboards/finance_dashboard.html'
    elif "Хүний нөөц" in category.name:
        dummy_data = [{"Нэр": "Б.Бат-Эрдэнэ", "Хэлтэс": "IT", "Цалин": "3,500,000"}]
        template_name = 'dashboards/hr_dashboard.html'
    else:
        dummy_data = [{"Бараа": "Laptop", "Тоо": 2, "Дүн": 5000000}]
        template_name = 'dashboards/dashboard.html'

    return render(request, template_name, {
        'category': f"{category.name} (Preview)",
        'category_obj': category,
        'data': dummy_data
    })

# --- ТОХИРГОО ---

@login_required
def settings_page(request):
    """Тохиргооны хуудас"""
    if request.method == 'POST':
        category_id = request.POST.get('category_id')
        category = get_object_or_404(DashboardType, id=category_id)

        category.show_bar_chart = 'bar_chart' in request.POST
        category.show_pie_chart = 'pie_chart' in request.POST
        category.show_data_table = 'data_table' in request.POST

        category.save()
        messages.success(request, f"{category.name} тохиргоо хадгалагдлаа.")
        return redirect('settings_page')

    categories = DashboardType.objects.all()
    return render(request, 'dashboards/settings.html', {'categories': categories})

@login_required
def add_category(request):
    """Шинэ ангилал нэмэх"""
    if request.method == 'POST':
        name = request.POST.get('name')
        icon_name = request.POST.get('icon_name')
        template_file = request.FILES.get('template_file')

        if not name or not template_file:
            messages.error(request, "Бүх талбарыг бөглөнө үү.")
            return redirect('add_category')

        DashboardType.objects.create(
            name=name,
            icon_name=icon_name or "fa-solid fa-chart-line",
            template_file=template_file
        )

        messages.success(request, f"{name} амжилттай нэмэгдлээ.")
        return redirect('settings_page')

    return render(request, 'dashboards/add_category.html')

@login_required
def delete_category(request, category_id):
    """Ангилал устгах"""
    category = get_object_or_404(DashboardType, id=category_id)
    category_name = category.name
    category.delete()

    messages.warning(request, f"{category_name} устгагдлаа.")
    return redirect('settings_page')