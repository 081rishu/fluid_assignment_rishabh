import os
import uuid
from docx import Document

class DocumentRenderer:
    def __init__(self, output_dir: str = "generated"):
        self.output_dir = output_dir
        # Ensure output directory exists
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def render_docx(self, markdown_text: str) -> str:
        """
        Parses basic markdown structure and converts it into a Word document.
        Focuses on deterministic, consistent formatting.
        """
        doc = Document()
        
        for line in markdown_text.split('\n'):
            line = line.strip()
            if not line:
                continue
            
            # Handle headings
            if line.startswith('### '):
                doc.add_heading(line.replace('### ', ''), level=3)
            elif line.startswith('## '):
                doc.add_heading(line.replace('## ', ''), level=2)
            elif line.startswith('# '):
                doc.add_heading(line.replace('# ', ''), level=1)
            # Handle list items
            elif line.startswith('- ') or line.startswith('* '):
                doc.add_paragraph(line[2:], style='List Bullet')
            # Handle bold text on single lines if needed
            elif line.startswith('**') and line.endswith('**'):
                p = doc.add_paragraph()
                p.add_run(line.replace('**', '')).bold = True
            # Standard paragraph
            else:
                doc.add_paragraph(line)

        # Generate unique filename
        filename = f"business_document_{uuid.uuid4().hex[:8]}.docx"
        filepath = os.path.join(self.output_dir, filename)
        doc.save(filepath)
        
        return filepath