# جلسه ۴

تکمیل پروژه جلسه سوم (`university`) با استفاده کامل از **Bootstrap 5 (RTL)**:

1. **نمایش همه رکوردها به‌صورت جدول با رنگ متفاوت ردیف‌ها (`table-striped`):**
   - صفحه جدید `/records/` ([records_list.html](./university/uni/templates/uni/records_list.html)) تمام رکوردهای `Professor` و `Course` را در دو جدول مجزا با کلاس `table-striped` نمایش می‌دهد.
   - صفحات [professors_list.html](./university/uni/templates/uni/professors_list.html)، [professor_courses.html](./university/uni/templates/uni/professor_courses.html) و [course_detail.html](./university/uni/templates/uni/course_detail.html) نیز با جداول `table-striped` بوت‌استرپ بازطراحی شدند.
2. **صفحه اول هماوا فقط با Bootstrap و کارت‌های Bootstrap:**
   - قالب [hamava_login.html](./university/uni/templates/uni/hamava_login.html) بدون هیچ‌گونه Tailwind یا CSS سفارشی و صرفاً با Bootstrap 5 RTL و کامپوننت‌های `card` و `accordion` طراحی شد.

## اجرای پروژه و تست‌ها

```bash
cd university
../../.venv/bin/python manage.py test
../../.venv/bin/python manage.py runserver
```
