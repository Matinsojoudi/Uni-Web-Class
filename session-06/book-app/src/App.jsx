import { Route, Routes } from 'react-router-dom'
import BookCard from './components/BookCard'
import { BOOKS } from './data/books'
import BookDetails from './pages/BookDetails'

function BooksHome() {
  return (
    <div className="page-container">
      <header className="page-header">
        <h1>نمایشگاه کتاب‌های برنامه‌نویسی وب</h1>
        <p>برای مشاهده جزئیات کامل هر کتاب روی کارت آن کلیک کنید</p>
      </header>

      <main className="books-grid">
        {BOOKS.map((book) => (
          <BookCard key={book.id} book={book} />
        ))}
      </main>
    </div>
  )
}

function App() {
  return (
    <Routes>
      <Route path="/" element={<BooksHome />} />
      <Route path="/Books/Details/:bookInfo" element={<BookDetails />} />
    </Routes>
  )
}

export default App
