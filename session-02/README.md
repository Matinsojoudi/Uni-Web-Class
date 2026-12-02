# جلسه ۲

تکمیل پروژه جلسه اول (`university`) با اضافه کردن اپلیکیشن `uni`:

1. **مدل‌ها (`uni/models.py`):**
   - `Professor` (استاد): نام، نام خانوادگی، کد استادی، دانشکده
   - `Course` (درس): عنوان درس، کد درس، تعداد واحد، ارتباط `ForeignKey` به استاد
2. **دیتابیس و پنل ادمین (`uni/admin.py`):**
   - اجرای `makemigrations uni` و `migrate`
   - ثبت مدل‌های `Professor` و `Course` در پنل ادمین جنگو
3. **افزودن رکورد با Django Shell:**

```bash
cd university
../../.venv/bin/python manage.py shell
```

```python
from uni.models import Professor, Course

p1, _ = Professor.objects.get_or_create(
    professor_code="1001",
    defaults={"first_name": "علی", "last_name": "محمدی", "department": "مهندسی کامپیوتر"},
)
p2, _ = Professor.objects.get_or_create(
    professor_code="1002",
    defaults={"first_name": "سارا", "last_name": "احمدی", "department": "مهندسی کامپیوتر"},
)

Course.objects.get_or_create(
    code="CE101",
    defaults={"title": "کارگاه برنامه‌نویسی وب", "units": 2, "professor": p1},
)
Course.objects.get_or_create(
    code="CE202",
    defaults={"title": "پایگاه داده", "units": 3, "professor": p2},
)
```

4. **صفحه ورود هماوا فقط با HTML (`uni/templates/uni/hamava_login.html`):**
   - بدون استفاده از CSS یا JavaScript (صرفاً HTML خالص با چیدمان راست‌به‌چپ `dir="rtl"`)
   - ستون سمت راست: فرم ورود (شماره دانشجویی و رمز عبور)
   - ستون سمت چپ: نمایش اطلاعیه‌های آموزشی برای کاربران
   - قابل مشاهده در مسیر اصلی `/`

## اجرای پروژه و تست‌ها

```bash
cd university
../../.venv/bin/python manage.py test
../../.venv/bin/python manage.py runserver
```
