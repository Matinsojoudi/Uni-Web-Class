import { Link } from 'react-router-dom'

function BookCard({ book }) {
  const detailsPath = `/Books/Details/${encodeURIComponent(book.title)}-${book.bookNumber}`

  return (
    <Link to={detailsPath} className="book-card-link">
      <article className="book-card">
        <img src={book.image} alt={book.title} className="book-image" />
        <div className="book-content">
          <h2 className="book-title">{book.title}</h2>
          <p className="book-description">{book.description}</p>
          <div className="book-footer">
            <span className="book-price">{book.price}</span>
            <span className="book-btn">جزئیات بیشتر</span>
          </div>
        </div>
      </article>
    </Link>
  )
}

export default BookCard
