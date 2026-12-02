# جلسه ۸

تکمیل پروژه جلسه هفتم (`university/uni`) با **CRUD کامل مبتنی بر Class-Based Views**، **کنترل دسترسی کاربر لاگین‌شده** و **قالب پایه مشترک**:

1. **ویوهای Class-Based برای ایجاد، نمایش، ویرایش و حذف (`uni/views.py` و `uni/urls.py`):**
   - استاد: `ProfessorListView`, `ProfessorCreateView`, `ProfessorUpdateView`, `ProfessorDeleteView`
   - درس: `CourseListView`, `CourseDetailView`, `CourseCreateView`, `CourseUpdateView`, `CourseDeleteView`
   - احراز هویت: `UserLoginView(LoginView)` و `UserLogoutView(LogoutView)`
   - محدودسازی ویرایش و حذف فقط برای کاربران لاگین‌شده با `LoginRequiredMixin`
2. **قالب پایه مشترک (`uni/templates/uni/base.html`):**
   - شامل **Header** و **Footer** مشترک برای تمام صفحات نمایش و مدیریت رکوردهای اساتید و دروس

## اجرای پروژه و تست‌ها

```bash
cd university
../../.venv/bin/python manage.py test
../../.venv/bin/python manage.py runserver
```
