# VerifyEmail

A small REST API built with **Python** and **FastAPI** to inspect email addresses using format checks, a list of known disposable-email domains, and DNS MX lookups.

## Features

- Checks whether an email address has a valid-looking format.
- Flags domains found in the project's disposable-email domain list.
- Checks whether the domain publishes DNS MX records.
- Returns a JSON response with the individual checks and explanatory details.

## Tech stack

- Python
- FastAPI
- Uvicorn
- dnspython

## Run locally

1. Clone the repository and enter the project directory.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the API:

   ```bash
   uvicorn main:app --reload
   ```

4. Open the interactive API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Endpoint

- `POST /verify-email`

The endpoint returns the address and the results of the format, MX-record, and disposable-domain checks.

## Limitations

An MX record indicates that a domain is configured to receive email; it does **not** prove that a particular mailbox exists or that a message will be delivered. Disposable-domain detection depends on the list maintained by this project. This project does not send a verification email.

---

Built as a practical Python API project.
