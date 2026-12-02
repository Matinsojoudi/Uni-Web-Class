import { Link, useParams } from 'react-router-dom'
import { BOOKS } from '../data/books'

function BookDetails() {
  const { bookInfo } = useParams()
  const decoded = decodeURIComponent(bookInfo || '')
  const lastDashIndex = decoded.lastIndexOf('-')
  const bookNumber = lastDashIndex !== -1 ? decoded.slice(lastDashIndex + 1) : ''

  const book = BOOKS.find((item) => item.bookNumber === bookNumber)

  if (!book) {
    return (
      <div className="page-container">
        <div className="details-card">
          <h2>کتاب مورد نظر یافت نشد</h2>
          <Link to="/" className="book-btn">
            بازگشت به لیست کتاب‌ها
          </Link>
        </div>
      </div>
    )
  }

  return (
    <div className="page-container">
      <div className="details-card">
        <img src={book.image} alt={book.title} className="details-image" />
        <div className="details-body">
          <span className="details-badge">شماره کتاب: {book.bookNumber}</span>
          <h1>{book.title}</h1>
          <p className="details-lead">{book.description}</p>
          <p className="details-full">{book.fullDescription}</p>

          <div className="details-meta">
            <div><strong>نویسنده:</strong> {book.author}</div>
            <div><strong>ناشر:</strong> {book.publisher}</div>
            <div><strong>تعداد صفحات:</strong> {book.pages} صفحه</div>
            <div><strong>سال انتشار:</strong> {book.year}</div>
          </div>

          <div className="book-footer">
            <span className="book-price">مبلغ: {book.price}</span>
            <Link to="/" className="book-btn">
              بازگشت به لیست کتاب‌ها
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}

export default BookDetails
