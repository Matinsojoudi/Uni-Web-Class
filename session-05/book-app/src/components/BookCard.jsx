function BookCard({ image, title, description, price }) {
  return (
    <article className="book-card">
      <img src={image} alt={title} className="book-image" />
      <div className="book-content">
        <h2 className="book-title">{title}</h2>
        <p className="book-description">{description}</p>
        <div className="book-footer">
          <span className="book-price">{price}</span>
          <button type="button" className="book-btn">
            مشاهده کتاب
          </button>
        </div>
      </div>
    </article>
  )
}

export default BookCard
