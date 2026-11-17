import Foundation
import Vision
import AppKit

let args = CommandLine.arguments
if args.count < 2 {
    print("Usage: ocr_engine <imagePath1> [imagePath2...]")
    exit(1)
}

for i in 1..<args.count {
    let imagePath = args[i]
    guard let image = NSImage(contentsOfFile: imagePath),
          let tiffData = image.tiffRepresentation,
          let bitmap = NSBitmapImageRep(data: tiffData),
          let cgImage = bitmap.cgImage else {
        continue
    }

    let request = VNRecognizeTextRequest()
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = true

    let handler = VNImageRequestHandler(cgImage: cgImage, options: [:])
    do {
        try handler.perform([request])
        guard let observations = request.results else { continue }
        print("=== PAGE: \(imagePath) ===")
        for obs in observations {
            print(obs.topCandidates(1).first?.string ?? "")
        }
    } catch {
        // pass
    }
}
