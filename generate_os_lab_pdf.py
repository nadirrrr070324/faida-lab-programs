"""
Generate PDF for OS Lab Report with terminal screenshots
Includes cover page and lab programs with execution screenshots
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import os


def create_cover_page(canvas, doc):
    """Create the cover page of the OS lab report using the provided image."""
    canvas.saveState()
    
    # Use the cover page image
    try:
        cover_img = Image("os_cover_page.png", width=letter[0] - 100, height=letter[1] - 100)
        cover_img.drawOn(canvas, 50, 50)
        
        # Add GitHub link text over the image (positioned based on the format)
        canvas.setFont("Helvetica-Bold", 12)
        canvas.setFillColor(colors.black)
        canvas.drawString(210, 420, "GITHUB LINK:")
        canvas.setFont("Helvetica", 11)
        canvas.drawString(380, 420, "https://github.com/nadirrrr070324/faida-lab-programs")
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
    story.append(Paragraph("EXPERIMENT 1: MISC COMMANDS, REDIRECTION AND PIPES", styles['Heading1']))
    story.append(Spacer(1, 0.2 * inch))
    
    aim = """
    <b>AIM:</b><br/>
    To use miscellaneous Linux commands (date, cal, who, whoami, echo, clear,
    history, wc, sort, grep, find) and redirect their output to files using
    >, >> and pipes.
    """
    story.append(Paragraph(aim, styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    # Add terminal screenshot
    if os.path.exists("terminal_screenshot1.png"):
        story.append(Paragraph("<b>TERMINAL EXECUTION SCREENSHOT:</b>", styles['Heading2']))
        story.append(Spacer(1, 0.1 * inch))
        img = Image("terminal_screenshot1.png", width=6*inch, height=4*inch)
        story.append(img)
        story.append(Spacer(1, 0.2 * inch))
    
    if os.path.exists("terminal_screenshot2.jpg"):
        story.append(Paragraph("<b>ADDITIONAL COMMANDS OUTPUT:</b>", styles['Heading2']))
        story.append(Spacer(1, 0.1 * inch))
        img = Image("terminal_screenshot2.jpg", width=6*inch, height=4*inch)
        story.append(img)
        story.append(Spacer(1, 0.2 * inch))
    
    result = """
    <b>RESULT:</b><br/>
    The miscellaneous commands were executed and their outputs were successfully
    redirected and piped using >, >> and | operators.
    """
    story.append(Paragraph(result, styles['Normal']))


def add_lab2_content(story, styles):
    """Add Lab 2 content to the story."""
    story.append(PageBreak())
    story.append(Paragraph("EXPERIMENT 2: PROCESS MONITORING AND CONTROL WITH SHELL SCRIPTING", styles['Heading1']))
    story.append(Spacer(1, 0.2 * inch))
    
    aim = """
    <b>AIM:</b><br/>
    To monitor and control processes using ps, top, kill, jobs, bg and fg, and
    write a shell script that uses variables, conditions and loops to automate
    a file-management task.
    """
    story.append(Paragraph(aim, styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    # Read the lab 2 text file
    lab2_file = "OS_25MVCSER0415_Lab 2.txt"
    if os.path.exists(lab2_file):
        with open(lab2_file, 'r') as f:
            content = f.read()
        story.append(Paragraph("<b>PROGRAM DESCRIPTION:</b>", styles['Heading2']))
        story.append(Spacer(1, 0.1 * inch))
        story.append(Preformatted(content, styles['CustomCode']))
    
    result = """
    <b>RESULT:</b><br/>
    Processes were monitored and controlled successfully using ps, top, kill,
    jobs, bg and fg, and a shell script using variables, conditions and loops
    automated a file-management task successfully.
    """
    story.append(Paragraph(result, styles['Normal']))


def add_lab3_content(story, styles):
    """Add Lab 3 content to the story."""
    story.append(PageBreak())
    story.append(Paragraph("EXPERIMENT 3: PROCESS SYSTEM CALLS", styles['Heading1']))
    story.append(Spacer(1, 0.2 * inch))
    
    aim = """
    <b>AIM:</b><br/>
    To write programs that use the process system calls fork(), exec(), wait(),
    getpid() and getppid(), and explain the parent-child relationship from the
    output.
    """
    story.append(Paragraph(aim, styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    # Read the lab 3 text file
    lab3_file = "OS_25MVCSER0415_Lab 3.txt"
    if os.path.exists(lab3_file):
        with open(lab3_file, 'r') as f:
            content = f.read()
        story.append(Paragraph("<b>PROGRAM DESCRIPTION:</b>", styles['Heading2']))
        story.append(Spacer(1, 0.1 * inch))
        story.append(Preformatted(content, styles['CustomCode']))
    
    result = """
    <b>RESULT:</b><br/>
    Programs using fork(), exec(), wait(), getpid() and getppid() were compiled
    and executed successfully, and the parent-child relationship was verified
    from the output.
    """
    story.append(Paragraph(result, styles['Normal']))


def add_lab4_content(story, styles):
    """Add Lab 4 content to the story."""
    story.append(PageBreak())
    story.append(Paragraph("EXPERIMENT 4: FILE COPY USING SYSTEM CALLS", styles['Heading1']))
    story.append(Spacer(1, 0.2 * inch))
    
    aim = """
    <b>AIM:</b><br/>
    To write a program that copies a file using the I/O system calls open(),
    read(), write() and close(), and handles errors returned by each call.
    """
    story.append(Paragraph(aim, styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))
    
    # Read the lab 4 text file
    lab4_file = "OS_25MVCSER0415_Lab 4.txt"
    if os.path.exists(lab4_file):
        with open(lab4_file, 'r') as f:
            content = f.read()
        story.append(Paragraph("<b>PROGRAM DESCRIPTION:</b>", styles['Heading2']))
        story.append(Spacer(1, 0.1 * inch))
        story.append(Preformatted(content, styles['CustomCode']))
    
    result = """
    <b>RESULT:</b><br/>
    The file was copied successfully using the open(), read(), write() and
    close() system calls, and errors returned by each call were detected
    and handled using perror().
    """
    story.append(Paragraph(result, styles['Normal']))


def create_pdf(output_filename="OS_Lab_Report.pdf"):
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
    
    # Add Lab 3 content
    add_lab3_content(story, styles)
    
    # Add Lab 4 content
    add_lab4_content(story, styles)
    
    # Build the PDF
    doc.build(story, onFirstPage=create_cover_page)
    
    print(f"PDF created successfully: {output_filename}")


if __name__ == "__main__":
    # Change to the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    create_pdf()
