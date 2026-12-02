# جلسه ۵

تکمیل پروژه جلسه چهارم و شروع کار با **React**:

## بخش اول: Django Generic Views (`university/uni`)
در [uni/views.py](./university/uni/views.py) و [uni/urls.py](./university/uni/urls.py) ویوها به کلاس‌های Generic جنگو تبدیل شدند:
- `ProfessorListView(ListView)`: نمایش لیست اساتید در `/professors/`
- `ProfessorCoursesView(ListView)`: نمایش دروس هر استاد در `/professors/<id>/`
- `CourseListView(ListView)`: نمایش لیست کل دروس در `/courses/` ([courses_list.html](./university/uni/templates/uni/courses_list.html))
- `CourseDetailView(DetailView)`: نمایش جزئیات درس در `/courses/<id>/`
- `HamavaLoginView(TemplateView)` و `RecordsListView(TemplateView)` برای صفحه ورود هماوا و جدول رکوردها

## بخش دوم: اپلیکیشن React کارت کتاب (`book-app`)
اپلیکیشن React با Vite در پوشه [`book-app`](./book-app) ایجاد شد:
- کامپوننت [BookCard.jsx](./book-app/src/components/BookCard.jsx) شامل:
  - عکس کتاب (`image`)
  - نام کتاب (`title`)
  - توضیحات (`description`)
  - مبلغ کتاب (`price`)

## نحوه اجرای بخش‌ها

```bash
# اجرای جنگو و تست‌ها
cd university
../../.venv/bin/python manage.py test
../../.venv/bin/python manage.py runserver

# اجرای اپلیکیشن React
cd book-app
npm install
npm run dev
```
