import Foundation
import PDFKit
import Vision

let pdfPath = "Resources/cfa l1 premprac Equ, Eth.pdf"
guard let doc = PDFDocument(url: URL(fileURLWithPath: pdfPath)) else {
    print("Cannot open PDF")
    exit(1)
}

print("OCR-ing Ethics pages 85 to 178...")

var pageTexts: [Int: String] = [:]
let req = VNRecognizeTextRequest()
req.recognitionLevel = .accurate
req.usesLanguageCorrection = true

for p in 84..<178 {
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
    pageTexts[p + 1] = lines.joined(separator: "\n")
    if (p + 1) % 20 == 0 || p + 1 == 178 {
        print("Processed through page \(p + 1)...")
    }
}

// Join Question text (pages 85-118)
var questionsText = ""
for p in 85...118 {
    questionsText += "\n" + (pageTexts[p] ?? "")
}

// Join Answer text (pages 119-178)
var answersText = ""
for p in 119...178 {
    answersText += "\n" + (pageTexts[p] ?? "")
}

// Save raw text dumps for Python parser
try? questionsText.write(toFile: "extracted_data/premprac_ethics_questions_raw.txt", atomically: true, encoding: .utf8)
try? answersText.write(toFile: "extracted_data/premprac_ethics_answers_raw.txt", atomically: true, encoding: .utf8)

print("Saved raw text dumps to extracted_data/")
