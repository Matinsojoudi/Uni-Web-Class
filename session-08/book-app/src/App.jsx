import { useEffect, useState } from 'react'
import { Route, Routes } from 'react-router-dom'
import BookCard from './components/BookCard'
import { BOOKS } from './data/books'
import BookDetails from './pages/BookDetails'

function BooksHome() {
  const [currentIndex, setCurrentIndex] = useState(0)
  const [showDescription, setShowDescription] = useState(true)

  const currentBook = BOOKS[currentIndex]

  const handlePrev = () => {
    setCurrentIndex((prev) => (prev === 0 ? BOOKS.length - 1 : prev - 1))
  }

  const handleNext = () => {
    setCurrentIndex((prev) => (prev === BOOKS.length - 1 ? 0 : prev + 1))
  }

  useEffect(() => {
    document.title = `${currentBook.title} | نمایشگاه کتاب`
  }, [currentBook.title])

  useEffect(() => {
    const handleKeyDown = (event) => {
      if (event.key === 'ArrowRight') {
        handlePrev()
      } else if (event.key === 'ArrowLeft') {
        handleNext()
      }
    }
    window.addEventListener('keydown', handleKeyDown)
    return () => window.removeEventListener('keydown', handleKeyDown)
  }, [])

  return (
    <div className="page-container">
      <header className="page-header">
        <h1>نمایشگاه کتاب‌های برنامه‌نویسی وب</h1>
        <p>
          کتاب {currentIndex + 1} از {BOOKS.length} (با دکمه‌های چپ و راست جابه‌جا شوید)
        </p>
      </header>

      <main className="carousel-wrapper">
        <button
          type="button"
          className="nav-circle-btn"
          onClick={handlePrev}
          aria-label="کتاب قبلی"
          title="کتاب قبلی"
        >
          &rarr;
        </button>

        <BookCard
          book={currentBook}
          showDescription={showDescription}
          onToggleDescription={() => setShowDescription((prev) => !prev)}
        />

        <button
          type="button"
          className="nav-circle-btn"
          onClick={handleNext}
          aria-label="کتاب بعدی"
          title="کتاب بعدی"
        >
          &larr;
        </button>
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
