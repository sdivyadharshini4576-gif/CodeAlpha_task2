import re
import sys
from pathlib import Path

def security_scan(file_name):
    path = Path(file_name)

    if not path.is_file():
        print("File not found!")
        return

    code = path.read_text(encoding="utf-8")

    checks = [
        (r'\beval\s*\(', "Use of eval()",
         "Avoid eval()."),

        (r'\bexec\s*\(', "Use of exec()",
         "Avoid dynamic code execution."),

        (r'password\s*=\s*["\'][^"\']+["\']',
         "Hardcoded Password",
         "Use environment variables."),

        (r'debug\s*=\s*True',
         "Debug Mode Enabled",
         "Disable debug mode in production."),

        (r'hashlib\.(md5|sha1)\s*\(',
         "Weak Hashing",
         "Use secure hashing algorithms.")
    ]

    print("\n===== SECURE CODING REVIEW =====")
    print("File:", path.name)

    found = 0

    for pattern, issue, solution in checks:
        for match in re.finditer(pattern, code, re.I):
            line = code[:match.start()].count("\n") + 1
            found += 1
            print("\n[WARNING]", issue)
            print("Line:", line)
            print("Solution:", solution)

    print("\n===== SCAN SUMMARY =====")
    print("Total issues found:", found)
    print("Security scan completed!")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        security_scan(sys.argv[1])
    else:
        print("Usage: python main.py sample_app.py")