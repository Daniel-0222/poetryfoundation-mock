### 描述

The application crashes on startup because the `seed_data` module cannot be found. The app tries to import `seed_database` from `seed_data` when initializing the database, but no such file exists in the project.

### 复现步骤

1. Clone the repository
2. Install dependencies with `pip install -r requirements.txt`
3. Run `python app.py`
4. Observe the error

### 期望行为

The application should start successfully, create the database, and seed it with initial poetry data so that the site has content to display.

### 实际行为

The application crashes with a `ModuleNotFoundError: No module named 'seed_data'` error and never starts.

### 补充信息

This is a blocking issue - the application cannot run at all without this file.
