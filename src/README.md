# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Sign up for activities

## Getting Started

1. Install the dependencies:

   ```
   pip install -r ../requirements.txt
   ```

2. Run the application:

   ```
   cd ..
   ./run.sh
   ```

3. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity                                             |
| DELETE | `/activities/{activity_name}/participants?email=student@mergington.edu` | Unregister a student from an activity                               |

## Run Backend Tests

From the repository root:

```
pytest tests/ -v
```

### Test Report Formats

Generate all three report formats (JUnit XML, HTML, JSON):

```
mkdir -p test-results
pytest tests/ -v \
  --junitxml=test-results/junit.xml \
  --html=test-results/report.html \
  --self-contained-html \
  --json-report --json-report-file=test-results/report.json
```

#### 1. JUnit XML Report
Standard format for CI/CD platforms and test dashboards. Machine-readable and widely supported.

```
pytest tests/ -v --junitxml=test-results/junit.xml
```

#### 2. HTML Report
Visual, human-friendly report. Self-contained file with embedded styling and easy navigation.

```
pytest tests/ -v --html=test-results/report.html --self-contained-html
```

Open in browser: `open test-results/report.html`

#### 3. JSON Report
Machine-readable format for custom parsing, integration with dashboards, or programmatic analysis.

```
pytest tests/ -v --json-report --json-report-file=test-results/report.json
```

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.

## Test Architecture

Backend tests follow the **Arrange-Act-Assert (AAA)** pattern for clarity:

- **Arrange:** Set up test inputs and preconditions (e.g., email, activity name).
- **Act:** Execute the behavior under test (e.g., call POST /activities/{activity_name}/signup).
- **Assert:** Verify expected outcomes (response status, message, state changes).

This structure makes tests easy to read, maintain, and extend.
