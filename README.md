Absolutely — here’s a **clean, icon-free version** of your `README.md`, ready to drop into your project folder:

---

```markdown
# Phone Number Info Script

This project parses phone numbers to display their timezone, geolocation, and service provider using the `phonenumbers` Python library.

---

## Features
- Accepts phone numbers in international E.164 format (for example, `+17737332173`)
- Displays:
  - Timezone
  - Geographic region
  - Carrier / service provider
- Includes input validation and error handling for incorrect formats

---

## Project Structure
```

phone-info/
│
├── phone.py              # main script
├── requirements.txt      # dependencies
└── README.md             # this file

````

---

## Virtual Environment Setup

You can run this project in an isolated Python environment on Windows, macOS, or Linux.

### Step 1 — Verify Python
Check that Python 3.8 or higher is installed:
```bash
python --version
````

or

```bash
python3 --version
```

If not installed, download it from [https://www.python.org/downloads/](https://www.python.org/downloads/).

---

### Step 2 — Create a Virtual Environment

**Windows**

```bash
python -m venv venv
```

**macOS / Linux**

```bash
python3 -m venv venv
```

---

### Step 3 — Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

You’ll know it’s active when your terminal prompt starts with `(venv)`.

---

### Step 4 — Install Required Packages

Install dependencies from the requirements file:

```bash
pip install -r requirements.txt
```

---

### Step 5 — Run the Script

**Windows**

```bash
python phone.py
```

**macOS / Linux**

```bash
python3 phone.py
```

---

## Required Packages

Your `requirements.txt` should include:

```
phonenumbers==8.13.38
```

(You can update this to the latest stable version.)

To generate or update this file manually:

```bash
pip freeze > requirements.txt
```

---

## Optional Development Tools

If you plan to extend or maintain the project, you can create a separate `requirements-dev.txt` for these tools:

```
black==24.4.2        # code formatter
flake8==7.0.0        # linter
ipython==8.26.0      # interactive shell
```

---

## Deactivating the Virtual Environment

When you’re finished working, deactivate the environment:

```bash
deactivate
```

---

## Example Output

**Input:**

```
Enter phone number with country code: +17737332173
```

**Output:**

```
Timezone: ('America/Chicago',)
Location: Illinois
Service provider: AT&T
```

---

## Notes

* Always use E.164 format for best results (`+<countrycode><number>`).
* Some VoIP or virtual numbers may not return carrier data.
* You can modify the code to set a default region such as `"US"` when parsing local numbers.

---

## Author

Marvin Evins
John Hancock College Prep — AP Computer Science Principles

```

---

Would you like me to add a small section explaining how to make VS Code automatically detect and use the virtual environment interpreter?
```
