# جلسه ۳

تکمیل پروژه جلسه دوم (`university`) با استفاده از **Django Templates**، **CSS** و **Tailwind CSS**:

## بخش اول: نمایش اساتید و دروس با Template
- **لیست اساتید** (`/professors/`): نمایش تمام اساتید با لینک به صفحه دروس هر استاد ([professors_list.html](./university/uni/templates/uni/professors_list.html))
- **دروس هر استاد** (`/professors/<id>/`): با کلیک روی نام هر استاد، دروس ارائه‌شده توسط او نمایش داده می‌شوند ([professor_courses.html](./university/uni/templates/uni/professor_courses.html))
- **جزئیات درس** (`/courses/<id>/`): با کلیک روی نام هر درس، مشخصات کامل آن نمایش داده می‌شود ([course_detail.html](./university/uni/templates/uni/course_detail.html))

## بخش دوم: طراحی صفحه اصلی هماوا (دانشگاه ارومیه)
- طراحی صفحه ورود [hamava_login.html](./university/uni/templates/uni/hamava_login.html) مشابه صفحه اصلی `https://hamava.urmia.ac.ir/` با ترکیب **Tailwind CSS** و فایل استایل [hamava.css](./university/uni/static/uni/css/hamava.css):
  - هدر شامل لوگو و نام دانشگاه ارومیه، عنوان سامانه و دکمه زبان
  - ستون راست: فرم ورود به سامانه، چک‌باکس مرا به خاطر بسپار، دکمه ورود، بازیابی رمز عبور و ورود از طریق پنجره واحد
  - ستون وسط: کارت ثبت‌نام پذیرفته‌شدگان با بلوک‌های سبز و تاریخ شروع/پایان
  - ستون چپ: باکس اطلاعیه‌ها با قابلیت باز شدن متن هر اطلاعیه

## اجرای پروژه و تست‌ها

```bash
cd university
../../.venv/bin/python manage.py test
../../.venv/bin/python manage.py runserver
```
