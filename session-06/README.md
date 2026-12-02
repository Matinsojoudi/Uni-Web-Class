# جلسه ۶

تکمیل پروژه جلسه پنجم در دو بخش **Django** و **React**:

## بخش اول: فرم‌های ثبت و اعتبارسنجی (Validators) در جنگو (`university/uni`)
- **اعتبارسنجی‌های سفارشی** در [uni/validators.py](./university/uni/validators.py) و متصل‌شده در [uni/models.py](./university/uni/models.py):
  - **کد درس (`Course.code`):** دقیقاً ۴ عدد انگلیسی و سپس ۲ حرف بزرگ انگلیسی (`^[0-9]{4}[A-Z]{2}$`، مانند `1234AB`)
  - **نام خانوادگی استاد (`Professor.last_name`):** طول بین ۵ تا ۱۰ حرف
- **فرم‌ها و ویوهای ثبت:**
  - `ProfessorForm` و `CourseForm` در [uni/forms.py](./university/uni/forms.py)
  - `ProfessorCreateView` (`/professors/create/`) و `CourseCreateView` (`/courses/create/`) در [uni/views.py](./university/uni/views.py)

## بخش دوم: مسیریابی (Routing) در پروژه React (`book-app`)
- نصب و پیکربندی `react-router-dom` در [main.jsx](./book-app/src/main.jsx) و [App.jsx](./book-app/src/App.jsx)
- با کلیک روی هر کارت در [BookCard.jsx](./book-app/src/components/BookCard.jsx)، کاربر به مسیر `/Books/Details/<book name>-<booknumber>` هدایت می‌شود و اطلاعات تکمیلی کتاب در [BookDetails.jsx](./book-app/src/pages/BookDetails.jsx) نمایش داده می‌شود.

## نحوه اجرا

```bash
# تست‌ها و اجرای جنگو
cd university
../../.venv/bin/python manage.py test
../../.venv/bin/python manage.py runserver

# اجرای پروژه React
cd book-app
npm install
npm run dev
```
