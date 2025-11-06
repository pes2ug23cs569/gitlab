# Reflection – Lab 5: Static Code Analysis

### 1. Which issues were the easiest to fix, and which were the hardest? Why?
The easiest issues to fix were missing docstrings and logging format issues, as they only required adding short descriptions and replacing f-strings with lazy logging.  
The hardest issue was handling input validation because it required modifying function logic to ensure that invalid inputs are caught and logged properly.

---

### 2. Did the static analysis tools report any false positives? If so, describe one example.
No false positives were observed. All reported issues were valid and relevant to improving code quality, readability, and logging practices.

---

### 3. How would you integrate static analysis tools into your actual software development workflow?
Static analysis tools like Pylint, Bandit, and Flake8 can be integrated into a CI/CD pipeline using GitHub Actions or pre-commit hooks.  
This ensures code quality checks are automated for every commit or pull request, reducing manual review effort.

---

### 4. What tangible improvements did you observe in the code quality, readability, or robustness after applying the fixes?
After applying fixes:
- Code readability improved due to added docstrings and formatted logs.  
- Logging and input validation made the system more robust.  
- Pylint score increased from **4.8 → 10/10**, proving better quality and maintainability.  
