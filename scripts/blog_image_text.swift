// Local OCR only. Keep recognized text out of the release log and diagnostics.
import Vision

var results = [String]()
for path in CommandLine.arguments.dropFirst() {
    let request = VNRecognizeTextRequest()
    request.recognitionLanguages = ["nl-NL", "en-US", "ko-KR", "zh-Hans", "ja-JP", "ru-RU"]
    request.automaticallyDetectsLanguage = true
    request.usesLanguageCorrection = false
    do {
        try VNImageRequestHandler(url: URL(fileURLWithPath: path)).perform([request])
        let lines = (request.results ?? []).compactMap { $0.topCandidates(1).first?.string }
        results.append(lines.joined(separator: "\n"))
    } catch {
        FileHandle.standardError.write(Data("Cannot inspect \(path): \(error)\n".utf8))
        exit(1)
    }
}
FileHandle.standardOutput.write(try JSONEncoder().encode(results))
