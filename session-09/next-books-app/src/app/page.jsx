import Link from 'next/link';

export default function HomePage() {
  return (
    <main className="container">
      <div className="card" style={{ maxWidth: 620, margin: '2rem auto', textAlign: 'center' }}>
        <h1>سامانه کتابخانه آنلاین (Next.js)</h1>
        <p>تمرین جلسه نهم کارگاه برنامه‌نویسی وب - مسیریابی صفحات با App Router</p>
        <div>
          <Link href="/books" className="btn">
            مشاهده اطلاعات کل کتاب‌ها (/books)
          </Link>
        </div>
      </div>
    </main>
  );
}
