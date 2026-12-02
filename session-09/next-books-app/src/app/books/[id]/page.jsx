import Link from 'next/link';
import { notFound } from 'next/navigation';
import { BOOKS } from '../../../data/books';

export default async function BookDetailPage({ params }) {
  const { id } = await params;
  const book = BOOKS.find((item) => item.id === id);

  if (!book) {
    notFound();
  }

  return (
    <main className="container">
      <article className="card" style={{ maxWidth: 760, margin: '0 auto' }}>
        <span style={{ color: '#1d4ed8', fontWeight: 'bold', fontSize: '0.85rem' }}>
          کد کتاب: {book.id}
        </span>
        <h1>{book.title}</h1>
        <p style={{ fontWeight: 'bold' }}>{book.description}</p>
        <p>{book.fullDescription}</p>

        <div className="meta-box">
          <div><strong>نویسنده:</strong> {book.author}</div>
          <div><strong>ناشر:</strong> {book.publisher}</div>
          <div><strong>تعداد صفحات:</strong> {book.pages} صفحه</div>
          <div><strong>سال انتشار:</strong> {book.year}</div>
        </div>

        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <span className="price">مبلغ: {book.price}</span>
          <Link href="/books" className="btn">
            بازگشت به لیست کتاب‌ها
          </Link>
        </div>
      </article>
    </main>
  );
}
