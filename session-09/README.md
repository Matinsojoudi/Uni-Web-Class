# جلسه ۹

تکمیل پروژه جنگو و پیاده‌سازی پروژه **Next.js**:

## بخش اول: Session، Cookie و بازیابی رمز عبور با ایمیل (`university/uni`)
- **ذخیره تعداد بازدید و زمان آخرین بازدید در Session:**
  - پیاده‌سازی `VisitSessionMixin` در [uni/views.py](./university/uni/views.py) و نمایش در نوار اطلاع‌رسانی [base.html](./university/uni/templates/uni/base.html)
- **اخذ درس جهت تدریس برای هر استاد با Cookie:**
  - ویو `ProfessorSelectTeachingCourseView` در [uni/views.py](./university/uni/views.py) و نمایش دروس اخذشده در [professor_courses.html](./university/uni/templates/uni/professor_courses.html)
- **آماده‌سازی شرایط بازیابی رمز عبور با ایمیل:**
  - تنظیم `MAILERS` (`console.EmailBackend`) و `DEFAULT_FROM_EMAIL` در [settings.py](./university/university/settings.py)
  - افزودن مسیرهای `password_reset`، `password_reset_done`، `password_reset_confirm` و `password_reset_complete` در [uni/urls.py](./university/uni/urls.py) به همراه قالب‌های مربوطه

## بخش دوم: اپلیکیشن Next.js (`next-books-app`)
در پوشه [`next-books-app`](./next-books-app) یک اپلیکیشن Next.js (App Router) با مسیرهای زیر ایجاد شد:
- `/books`: نمایش اطلاعات کل کتاب‌ها ([src/app/books/page.jsx](./next-books-app/src/app/books/page.jsx))
- `/books/[id]`: نمایش اطلاعات یک کتاب ([src/app/books/[id]/page.jsx](./next-books-app/src/app/books/[id]/page.jsx))

## نحوه اجرا

```bash
# تست‌ها و اجرای جنگو
cd university
../../.venv/bin/python manage.py test
../../.venv/bin/python manage.py runserver

# اجرای پروژه Next.js
cd next-books-app
npm install
npm run dev
```
