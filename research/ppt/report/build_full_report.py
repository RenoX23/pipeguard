from pathlib import Path
import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from sections_prelim import build_preliminary_pages
from sections_chapters import (
    build_chapter_1, build_chapter_2, build_chapter_3,
    build_chapter_4, build_chapter_5, build_chapter_6,
    build_chapter_7, build_references
)

def build_full_dissertation_report():
    print("="*70)
    print("  Generating M.Tech Phase-1 Dissertation Report for PipeGuard")
    print("  Candidate: Renold Stephen R ([student ID]) | CHRIST University")
    print("="*70)

    doc = docx.Document()

    # Configure page margins strictly per university specifications
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.75)   # 1.75 inch binding margin
        section.right_margin = Inches(0.75)  # 0.75 inch margin
        section.page_width = Inches(8.27)    # A4 standard
        section.page_height = Inches(11.69)
        
        # Centered footer page number
        footer = section.footer
        f_p = footer.paragraphs[0]
        f_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        f_run = f_p.add_run()
        f_run.font.name = 'Times New Roman'
        f_run.font.size = Pt(10)
        
        fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
        instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
        fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
        fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
        f_run._r.append(fldChar1)
        f_run._r.append(instrText)
        f_run._r.append(fldChar2)
        f_run._r.append(fldChar3)

    print("-> Building Preliminary Pages (Title, Certificate, Bonafide, Ack, Decl, Abstract, TOC, LOF, LOT, Glossary)...")
    build_preliminary_pages(doc)

    print("-> Building Chapter 1: Introduction...")
    build_chapter_1(doc)

    print("-> Building Chapter 2: Literature Survey...")
    build_chapter_2(doc)

    print("-> Building Chapter 3: Problem Formulation & Objectives...")
    build_chapter_3(doc)

    print("-> Building Chapter 4: Proposed Methodology...")
    build_chapter_4(doc)

    print("-> Building Chapter 5: System Design and Implementation...")
    build_chapter_5(doc)

    print("-> Building Chapter 6: Results and Discussion...")
    build_chapter_6(doc)

    print("-> Building Chapter 7: Conclusion & Future Scope...")
    build_chapter_7(doc)

    print("-> Building References...")
    build_references(doc)

    output_path = Path(__file__).with_name("PipeGuard_Phase1_Report.preview.docx")
    doc.save(output_path)
    print(f"\nSUCCESS! Saved dissertation report to:\n  {output_path}")

    print("\nReport generation completed successfully!")

if __name__ == '__main__':
    build_full_dissertation_report()
