# Password Generator App with SQLite Authentication

This repository contains a simple Streamlit web application that generates
passwords and includes a basic user registration/login system backed by
SQLite.

## Key Features

* User credentials are stored in a local SQLite database (`users.db`).
* Registration and login are handled by SQL queries instead of a JSON file.
* The database file can be committed to GitHub or persisted on Streamlit Cloud
  to keep accounts between deploys.

> **Security warning:** passwords are stored in plaintext. This is for demo
> and learning purposes only; **do not use this approach in production.**

## Deployment Notes

- When deploying to Streamlit Cloud, the workspace filesystem is ephemeral, but
  you can persist files by committing them to your GitHub repository or by
  mounting an external volume. To keep the `users.db` file across restarts,
  include it in your Git repo or configure persistence in the Streamlit Cloud
  settings.

- If you prefer **not** to store credentials in source control, add
  `users.db` (and `users.json` if present) to a `.gitignore` file:

  ```gitignore
  users.db
  users.json
  ```

## Running Locally

```bash
pip install -r requirements.txt
streamlit run password_generator_web.py
```

## CLI Usage

The CLI script `password_generator_cli.py` simply contains the password
generation logic; it does not interact with the database.

## License

This project is provided for educational use and has no license. Use at your
own risk.