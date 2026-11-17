import subprocess
print("TeX binary check:")
res = subprocess.run(["/Library/TeX/texbin/pdflatex", "--version"], capture_output=True, text=True)
print(res.stdout.splitlines()[0])
