"""
Generate PDF for FAIDA Lab Report
Includes cover page and lab programs
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import os


def create_cover_page(canvas, doc):
    """Create the cover page of the lab report using the provided image."""
    canvas.saveState()
    
    # Use the cover page image
    try:
        cover_img = Image("cover_page.png", width=letter[0] - 100, height=letter[1] - 100)
        cover_img.drawOn(canvas, 50, 50)
        
        # Add GitHub link text over the image
        canvas.setFont("Helvetica-Bold", 12)
        canvas.setFillColor(colors.black)
        canvas.drawString(210, 380, "GITHUB LINK:")
        canvas.setFont("Helvetica", 11)
        canvas.drawString(380, 380, "https://github.com/nadirrrr070324/faida-lab-programs")
    except Exception as e:
        # Fallback to text if image not found
        print(f"Error loading cover image: {e}")
        canvas.setFont("Helvetica-Bold", 24)
        canvas.setFillColor(colors.darkblue)
        canvas.drawCentredString(letter[0] / 2, 700, "MALLA REDDY TECHNICAL CAMPUS")
        canvas.setFont("Helvetica-Bold", 18)
        canvas.drawCentredString(letter[0] / 2, 670, "Department of Computer Science & Engineering")
    
    canvas.restoreState()


def add_lab1_content(story, styles):
    """Add Lab 1 content to the story."""
    story.append(Paragraph("LAB 1: Python Essentials — Files, APIs & JSON", styles['Heading1']))
    story.append(Spacer(1, 0.2 * inch))
    
    lab1_desc = """
    <b>Q1.Q1.</b> Write a Python script that reads a CSV of student records, uses functions, 
    lists and dictionaries to compute per-student totals and grades, fetches supplementary 
    data from a public REST API (or a provided sample JSON file) using requests, parses the 
    JSON response, and saves the combined result to a new JSON file.
    """
    story.append(Paragraph(lab1_desc, styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    # Read the Python file
    lab1_file = "lab1_student_records.py"
    if os.path.exists(lab1_file):
        with open(lab1_file, 'r') as f:
            code = f.read()
        story.append(Paragraph("<b>Python Code:</b>", styles['Heading2']))
        story.append(Spacer(1, 0.1 * inch))
        story.append(Preformatted(code, styles['CustomCode']))
    else:
        story.append(Paragraph("Code file not found.", styles['Normal']))


def add_lab2_content(story, styles):
    """Add Lab 2 content to the story."""
    story.append(PageBreak())
    story.append(Paragraph("LAB 2: Data Cleaning & Manipulation with NumPy and Pandas", styles['Heading1']))
    story.append(Spacer(1, 0.2 * inch))
    
    lab2_desc = """
    <b>Q1.</b> Load a real-world dataset (e.g., Titanic or retail sales) into a Pandas DataFrame; 
    inspect its structure; handle missing values, duplicates and incorrect data types; then filter, 
    sort, group and aggregate the data. Compare a NumPy vectorised calculation with an equivalent 
    Python loop.
    """
    story.append(Paragraph(lab2_desc, styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    # Read the Python file
    lab2_file = "lab2_data_cleaning.py"
    if os.path.exists(lab2_file):
        with open(lab2_file, 'r') as f:
            code = f.read()
        story.append(Paragraph("<b>Python Code:</b>", styles['Heading2']))
        story.append(Spacer(1, 0.1 * inch))
        story.append(Preformatted(code, styles['CustomCode']))
    else:
        story.append(Paragraph("Code file not found.", styles['Normal']))


def create_pdf(output_filename="FAIDA_Lab_Report.pdf"):
    """Create the complete PDF report."""
    doc = SimpleDocTemplate(output_filename, pagesize=letter,
                          rightMargin=72, leftMargin=72,
                          topMargin=72, bottomMargin=18)
    
    story = []
    styles = getSampleStyleSheet()
    
    # Add custom styles
    styles.add(ParagraphStyle(name='CustomCode',
                            parent=styles['Code'],
                            fontName='Courier',
                            fontSize=8,
                            leading=10,
                            leftIndent=20,
                            rightIndent=20))
    
    # First page is the cover page
    story.append(Spacer(1, 1 * inch))
    
    # Add Lab 1 content
    add_lab1_content(story, styles)
    
    # Add Lab 2 content
    add_lab2_content(story, styles)
    
    # Build the PDF
    doc.build(story, onFirstPage=create_cover_page)
    
    print(f"PDF created successfully: {output_filename}")


if __name__ == "__main__":
    # Change to the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    create_pdf()
