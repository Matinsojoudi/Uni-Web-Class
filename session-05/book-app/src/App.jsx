import BookCard from './components/BookCard'

const createCoverSvg = (title, bgColor) =>
  `data:image/svg+xml;utf8,${encodeURIComponent(
    `<svg xmlns="http://www.w3.org/2000/svg" width="400" height="240" viewBox="0 0 400 240">
      <rect width="400" height="240" fill="${bgColor}" />
      <rect x="24" y="24" width="352" height="192" rx="12" fill="rgba(255,255,255,0.14)" />
      <text x="200" y="125" text-anchor="middle" fill="#ffffff" font-family="Tahoma, sans-serif" font-size="22" font-weight="bold">${title}</text>
    </svg>`
  )}`

const BOOKS = [
  {
    id: 1,
    title: 'آموزش جامع جنگو (Django)',
    description:
      'مرجع کامل طراحی وب‌سایت و API با فریم‌ورک جنگو شامل مدل‌ها، ویوهای جنریک، قالب‌ها و امنیت.',
    price: '۳۸۰,۰۰۰ تومان',
    image: createCoverSvg('Django', '#0f766e'),
  },
  {
    id: 2,
    title: 'برنامه‌نویسی مدرن با React',
    description:
      'آشنایی با کامپوننت‌ها، Hookها، مدیریت وضعیت و طراحی رابط کاربری تعاملی در پروژه‌های واقعی.',
    price: '۴۲۰,۰۰۰ تومان',
    image: createCoverSvg('React', '#1d4ed8'),
  },
  {
    id: 3,
    title: 'طراحی صفحات واکنش‌گرا با Bootstrap',
    description:
      'راهنمای عملی طراحی رابط کاربری راست‌به‌چپ با سیستم گرید، کارت‌ها و جداول استاندارد بوت‌استرپ.',
    price: '۲۹۰,۰۰۰ تومان',
    image: createCoverSvg('Bootstrap 5', '#6d28d9'),
  },
]

function App() {
  return (
    <div className="page-container">
      <header className="page-header">
        <h1>نمایشگاه کتاب‌های برنامه‌نویسی وب</h1>
        <p>تمرین جلسه پنجم - کامپوننت کارت کتاب با React</p>
      </header>

      <main className="books-grid">
        {BOOKS.map((book) => (
          <BookCard
            key={book.id}
            image={book.image}
            title={book.title}
            description={book.description}
            price={book.price}
          />
        ))}
      </main>
    </div>
  )
}

export default App
