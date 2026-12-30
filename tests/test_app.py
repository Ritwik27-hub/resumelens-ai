import unittest
from io import BytesIO
from app import app
from resumelens.documents import read_document


class AppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_report(self):
        response = self.client.post("/", data={"resume": "Python SQL", "job": "Python Tableau"})
        self.assertIn(b"Match report", response.data)
        self.assertIn(b"tableau", response.data)

    def test_missing_resume(self):
        response = self.client.post("/", data={"job": "Python"})
        self.assertIn(b"Enter both", response.data)

    def test_text_document(self):
        self.assertEqual(read_document("resume.txt", b"Python SQL"), "Python SQL")

    def test_docx_document(self):
        from docx import Document
        document = Document()
        document.add_paragraph("Python SQL")
        buffer = BytesIO()
        document.save(buffer)
        self.assertIn("Python SQL", read_document("resume.docx", buffer.getvalue()))

    def test_pdf_document(self):
        from pypdf import PdfWriter
        writer = PdfWriter()
        writer.add_blank_page(width=200, height=200)
        buffer = BytesIO()
        writer.write(buffer)
        self.assertIsInstance(read_document("resume.pdf", buffer.getvalue()), str)


if __name__ == "__main__":
    unittest.main()
