import Foundation
import PDFKit
import Vision

let pdfPath = "Resources/cfa l1 premprac PM, QA.pdf"
guard let doc = PDFDocument(url: URL(fileURLWithPath: pdfPath)) else {
    print("Cannot open PDF")
    exit(1)
}

print("PDF opened, pages: \(doc.pageCount)")

// Let's OCR pages 4 to 10
let req = VNRecognizeTextRequest()
req.recognitionLevel = .accurate
req.usesLanguageCorrection = true

for p in 4...10 {
    guard let page = doc.page(at: p) else { continue }
    let pageRect = page.bounds(for: .mediaBox)
    let image = NSImage(size: pageRect.size)
    image.lockFocus()
    guard let context = NSGraphicsContext.current?.cgContext else { continue }
    context.setFillColor(NSColor.white.cgColor)
    context.fill(pageRect)
    page.draw(with: .mediaBox, to: context)
    image.unlockFocus()
    guard let tiffData = image.tiffRepresentation,
          let bitmap = NSBitmapImageRep(data: tiffData),
          let cgImage = bitmap.cgImage else { continue }
    let h = VNImageRequestHandler(cgImage: cgImage, options: [:])
    try? h.perform([req])
    let lines = (req.results ?? []).compactMap { $0.topCandidates(1).first?.string }
    print("=== Page \(p+1) (lines: \(lines.count)) ===")
    for l in lines.prefix(8) {
        print("  \(l)")
    }
}
