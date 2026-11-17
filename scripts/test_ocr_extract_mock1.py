import pypdf, subprocess, tempfile, os, re

reader = pypdf.PdfReader('Resources/Mocks and their solutions/MOCK 1 SS1 ANS.pdf')
# Let's run OCR on pages 30 to 60 where Q25-Q55 are
with tempfile.TemporaryDirectory() as tmpdir:
    img_paths = []
    page_map = {}
    for i in range(30, 65):
        img = reader.pages[i].images[0]
        p = os.path.join(tmpdir, f'{i:03d}.png')
        with open(p, 'wb') as f: f.write(img.data)
        img_paths.append(p)
        page_map[p] = i

    res = subprocess.run(['/opt/homebrew/bin/tesseract'] + [img_paths[0], 'stdout'], capture_output=True)
    # Run in parallel or batch
    print("Testing OCR on select pages...")
    for p in img_paths:
        res = subprocess.run(['/opt/homebrew/bin/tesseract', p, 'stdout', '--oem', '1'], capture_output=True, text=True)
        txt = res.stdout
        for q_num in [30, 34, 38, 50]:
            if f"Question {q_num} of 90" in txt:
                print(f"*** FOUND Q{q_num} on page {page_map[p]} ***")
                m = re.search(r'Question\s+\d+\s+of\s+90\s*\n(.*?)(?:\n\s*A\.\s+)', txt, re.DOTALL)
                if m:
                    stem = m.group(1).strip()
                    stem = re.sub(r'^Level\s*I\s*CFA\s*Program.*?\n', '', stem, flags=re.IGNORECASE)
                    stem = re.sub(r'Mock\s*Exam\s*\d+\s*Session\s*\d+.*?\n', '', stem, flags=re.IGNORECASE)
                    stem = re.sub(r'^\s*Q\.\s*', '', stem)
                    stem = re.sub(r'\n\s*Q\.\s*', '\n', stem)
                    print(stem)
                    print("-" * 50)
