# CSC 20 Calculator Assignments

This repository contains three iterations of a calculator assignment for CSC 20.

## Iteration 1: Java calculator

The Java version is in the folder `CSC-20 Addition of Two Numbers Java/`. This was the first version of the assignment.

Although the original assignment was to add two numbers, this iteration was expanded into a basic calculator that can:

- Add two numbers
- Subtract two numbers
- Multiply two numbers
- Divide two numbers

The Java project includes both a console version and a graphical version:

- `addition.java` — runs in the terminal
- `additionGUI.java` — runs as a Swing desktop application

### Run the Java terminal version

```bash
cd "CSC-20 Addition of Two Numbers Java"
javac addition.java
java addition
```

Enter two integers and then enter `add`, `subtract`, `multiply`, or `divide`.

### (Optional) Run the Java GUI

```bash
cd "CSC-20 Addition of Two Numbers Java"
javac addition.java additionGUI.java
java additionGUI
```

## Iteration 2: Python calculator

The Python version is in the folder `CSC-20 Addition of Two Numbers Python/`. This iteration writes the calculator in Python and provides both a terminal program and a GUI.

The two files for this iteration are:

- `addition.py` — console calculator and reusable arithmetic functions
- `additionGUI.py` — Tkinter desktop calculator

Both Python files support addition, subtraction, multiplication, and division.

### Run the Python terminal version

```bash
cd "CSC-20 Addition of Two Numbers Python"
python3 addition.py
```

Enter two integers and choose `add`, `subtract`, `multiply`, or `divide`.

### Run the Python GUI

Tkinter must be available in the Python installation:

```bash
cd "CSC-20 Addition of Two Numbers Python"
python3 additionGUI.py
```

On macOS systems where `python3` does not include Tkinter, try:

```bash
/usr/bin/python3 additionGUI.py
```

Enter two integers, select an operation from the dropdown, and click **Calculate**.

## Iteration 3: Python Flask JSON microservice

This iteration implements the Flask web-service assignment. It accepts two numbers, adds them, and returns the inputs and sum as JSON. It does not include a calculator webpage or additional arithmetic operations.

The service provides these routes:

| Route | Method | Purpose |
| --- | --- | --- |
| `/` | GET | Confirm that the Flask microservice is running |
| `/test` | GET | Confirm that the API is ready |
| `/add` | GET | Add `num1` and `num2` from URL query parameters |
| `/add` | POST | Add `num1` and `num2` from a JSON request body |

If either number is missing or cannot be converted to a number, `/add` returns a JSON error with HTTP status `400`. Unexpected server errors return a JSON error with HTTP status `500`.

### Install Flask and run the service

Open Terminal at the repository root and run:

```bash
cd "CSC-20 Addition of Two Numbers Python"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

The service runs at [http://127.0.0.1:5000](http://127.0.0.1:5000). Open `/` or `/test` in a browser to check its status. Leave this Terminal window running while you test the API.

To check the status from another Terminal window:

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/test
```

### Test addition with GET

In another Terminal window, run:

```bash
curl "http://127.0.0.1:5000/add?num1=10&num2=20"
```

The response is JSON containing both numbers and their sum:

```json
{"num1":10.0,"num2":20.0,"result":30.0}
```

### Test addition with POST

Send the two numbers as JSON:

```bash
curl -X POST http://127.0.0.1:5000/add \
  -H "Content-Type: application/json" \
  -d '{"num1":10,"num2":20}'
```

This returns the same JSON response as the GET request. Press **Control + C** in the window running Flask to stop the service.

### Test invalid input

The service should reject invalid numbers with HTTP status `400` and a JSON error:

```bash
curl -i "http://127.0.0.1:5000/add?num1=not-a-number&num2=20"
```
