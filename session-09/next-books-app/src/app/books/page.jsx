import Link from 'next/link';
import { BOOKS } from '../../data/books';

export default function BooksListPage() {
  return (
    <main className="container">
      <header className="header">
        <h1>اطلاعات کل کتاب‌ها</h1>
        <p>برای مشاهده اطلاعات هر کتاب روی آن کلیک کنید</p>
      </header>

      <div className="grid">
        {BOOKS.map((book) => (
          <article key={book.id} className="card">
            <h2>{book.title}</h2>
            <p>{book.description}</p>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <span className="price">{book.price}</span>
              <Link href={`/books/${book.id}`} className="btn">
                مشاهده کتاب
              </Link>
            </div>
          </article>
        ))}
      </div>
    </main>
  );
}
