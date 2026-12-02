const createCoverSvg = (title, bgColor) =>
  `data:image/svg+xml;utf8,${encodeURIComponent(
    `<svg xmlns="http://www.w3.org/2000/svg" width="400" height="240" viewBox="0 0 400 240">
      <rect width="400" height="240" fill="${bgColor}" />
      <rect x="24" y="24" width="352" height="192" rx="12" fill="rgba(255,255,255,0.14)" />
      <text x="200" y="125" text-anchor="middle" fill="#ffffff" font-family="Tahoma, sans-serif" font-size="22" font-weight="bold">${title}</text>
    </svg>`
  )}`

export const BOOKS = [
  {
    id: 1,
    bookNumber: '101',
    slug: 'django-web-guide',
    title: 'آموزش جامع جنگو (Django)',
    description:
      'مرجع کامل طراحی وب‌سایت و API با فریم‌ورک جنگو شامل مدل‌ها، ویوهای جنریک، قالب‌ها و امنیت.',
    fullDescription:
      'این کتاب به‌صورت گام‌به‌گام معماری MTV در جنگو، کار با ORM، فرم‌ها، اعتبارسنجی‌های سفارشی، احراز هویت و پیاده‌سازی پروژه‌های واقعی دانشگاهی و سازمانی را آموزش می‌دهد.',
    price: '۳۸۰,۰۰۰ تومان',
    author: 'دکتر علی محمدیان',
    pages: 420,
    publisher: 'انتشارات دانشگاهی',
    year: '۱۴۰۵',
    image: createCoverSvg('Django', '#0f766e'),
  },
  {
    id: 2,
    bookNumber: '102',
    slug: 'modern-react-guide',
    title: 'برنامه‌نویسی مدرن با React',
    description:
      'آشنایی با کامپوننت‌ها، Hookها، مدیریت وضعیت و طراحی رابط کاربری تعاملی در پروژه‌های واقعی.',
    fullDescription:
      'در این کتاب با ساختار کامپوننتی React، مسیریابی با React Router، مدیریت داده‌ها، بهینه‌سازی رندر و اتصال به بک‌اندهای جنگو و REST API آشنا می‌شوید.',
    price: '۴۲۰,۰۰۰ تومان',
    author: 'سارا احمدیان',
    pages: 360,
    publisher: 'نشر علوم رایانه',
    year: '۱۴۰۵',
    image: createCoverSvg('React', '#1d4ed8'),
  },
  {
    id: 3,
    bookNumber: '103',
    slug: 'bootstrap-responsive-ui',
    title: 'طراحی صفحات واکنش‌گرا با Bootstrap',
    description:
      'راهنمای عملی طراحی رابط کاربری راست‌به‌چپ با سیستم گرید، کارت‌ها و جداول استاندارد بوت‌استرپ.',
    fullDescription:
      'آموزش کامل طراحی صفحات وب سازگار با موبایل و دسکتاپ با استفاده از نسخه راست‌به‌چپ Bootstrap 5، کارت‌ها، آکاردئون‌ها، فرم‌ها و جداول داده‌ای.',
    price: '۲۹۰,۰۰۰ تومان',
    author: 'مهندس رضا کریمی',
    pages: 280,
    publisher: 'انتشارات فنی',
    year: '۱۴۰۴',
    image: createCoverSvg('Bootstrap 5', '#6d28d9'),
  },
]
