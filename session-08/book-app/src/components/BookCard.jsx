import { Link } from 'react-router-dom'

function BookCard({ book, showDescription, onToggleDescription }) {
  const detailsPath = `/Books/Details/${encodeURIComponent(book.title)}-${book.bookNumber}`

  return (
    <article className="slider-book-card">
      <div className="slider-image-box">
        <img src={book.image} alt={book.title} className="book-image" />
      </div>

      <div className="book-content">
        <div className="book-title-row">
          <h2 className="book-title">{book.title}</h2>
          <span className="book-price">{book.price}</span>
        </div>

        <button
          type="button"
          className="toggle-desc-btn"
          onClick={onToggleDescription}
          aria-expanded={showDescription}
        >
          {showDescription ? '▲ بستن قسمت توضیحات' : '▼ باز کردن قسمت توضیحات'}
        </button>

        {showDescription && (
          <div className="book-desc-panel">
            <p className="book-description">{book.description}</p>
            <div className="book-footer">
              <span className="book-meta-small">نویسنده: {book.author}</span>
              <Link to={detailsPath} className="book-btn">
                مشاهده جزئیات کامل
              </Link>
            </div>
          </div>
        )}
      </div>
    </article>
  )
}

export default BookCard
