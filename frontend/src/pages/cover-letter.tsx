import React, { useState } from 'react';
import CoverLetterPreview, { CoverLetterData } from '@/components/CoverLetterPreview';
import { exportToPDF, exportViaPrint } from '@/utils/pdfExport';
import { Button } from '@/components/ui/button';
import { Download, Printer, Loader2 } from 'lucide-react';

const CoverLetterPage: React.FC = () => {
  const [clData, setClData] = useState<CoverLetterData>({
    senderName: "John Doe",
    senderEmail: "john@email.com",
    senderPhone: "(555) 123-4567",
    senderAddress: "New York, NY",
    date: new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }),
    recipientName: "Hiring Manager",
    recipientTitle: "Principal Engineer",
    company: "TechCorp Solutions",
    companyAddress: "San Francisco, CA",
    body: `I am writing to apply for the Full-Stack Developer role at TechCorp Solutions. Over the past few years I have built React and FastAPI web applications, focusing on clean API design, PDF text extraction workflows, and reliable automated checks.

At TechCorp Solutions, my recent project work improved operator turnaround by 30% by automating document parsing and structured report generation. I enjoy working across frontend TypeScript interfaces and backend Python services, and I am interested in applying that background to your analytics engineering team.

Thank you for your time and consideration. I would welcome the chance to discuss how my React and TypeScript work aligns with your current roadmap.`,
    closing: "Sincerely,"
  });

  const [downloading, setDownloading] = useState(false);

  const handleExport = async (method: 'pdf' | 'print') => {
    setDownloading(true);
    try {
      if (method === 'pdf') {
        await exportToPDF({
          filename: 'John_Doe_Cover_Letter.pdf',
          elementId: 'cover-letter-content',
        });
      } else if (method === 'print') {
        exportViaPrint('cover-letter-content', 'John_Doe_Cover_Letter.pdf');
      }
    } catch (err) {
      console.error("Export Error:", err);
    } finally {
      setTimeout(() => setDownloading(false), 800);
    }
  };

  return (
    <div className="min-h-screen bg-muted/30 py-12 px-4 font-sans">
      <div className="max-w-4xl mx-auto">
        <div className="mb-8 flex flex-col md:flex-row justify-between items-center gap-4 bg-card p-6 rounded-xl border border-border shadow-sm">
          <div>
            <h1 className="text-2xl font-bold text-foreground">Cover Letter Preview</h1>
            <p className="text-muted-foreground text-sm">Download your professional business letter for job applications.</p>
          </div>
          <div className="flex gap-2">
            <Button 
                variant="outline" 
                onClick={() => handleExport('print')}
                className="gap-2"
            >
                <Printer className="w-4 h-4" /> Print (Recommended for ATS)
            </Button>
            <Button 
                onClick={() => handleExport('pdf')} 
                disabled={downloading}
                className="gap-2"
            >
                {downloading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Download className="w-4 h-4" />}
                Export PDF
            </Button>
          </div>
        </div>

        {/* ATS Cover Letter Preview */}
        <div className="bg-white shadow-2xl rounded-sm overflow-hidden border border-gray-200">
           <CoverLetterPreview data={clData} />
        </div>
      </div>
    </div>
  );
};

export default CoverLetterPage;
