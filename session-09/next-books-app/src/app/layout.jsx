import './globals.css';

export const metadata = {
  title: 'کتابخانه آنلاین | Next.js',
  description: 'تمرین جلسه نهم کارگاه برنامه‌نویسی وب با Next.js',
};

export default function RootLayout({ children }) {
  return (
    <html lang="fa" dir="rtl">
      <body>{children}</body>
    </html>
  );
}
