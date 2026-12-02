# جلسه ۷

تکمیل پروژه React کتاب (`book-app`) با استفاده از **Hookهای `useState` و `useEffect`** مطابق طرح کلاس:

- **اسلایدر کارت کتاب** در [App.jsx](./book-app/src/App.jsx):
  - مدیریت ایندکس کتاب فعلی با `useState` و جابه‌جایی بین کتاب‌ها با دکمه‌های دایره‌ای چپ (`←`) و راست (`→`)
  - به‌روزرسانی عنوان صفحه (`document.title`) و پشتیبانی از کلیدهای جهت‌نمای کیبورد با `useEffect`
- **بخش باز و بسته شونده توضیحات** در [BookCard.jsx](./book-app/src/components/BookCard.jsx):
  - کنترل نمایش یا مخفی‌سازی توضیحات با `useState` و دکمه‌های `▲ بستن قسمت توضیحات` / `▼ باز کردن قسمت توضیحات`
  - حفظ مسیر جزئیات کامل کتاب (`/Books/Details/<book name>-<booknumber>`)

## نحوه اجرا

```bash
cd book-app
npm install
npm run dev
```
