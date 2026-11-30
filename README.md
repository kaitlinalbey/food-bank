# Food Bank Management System

A distributed computing course project that lets several food banks track their own inventory, find shortages and surpluses, and move food between each other. Each food bank runs its own web application node, and every node talks to one central REST API over HTTP and JSON.

**Team:** Kaitlin Albey, Alec Fox, Corey Rodgers, Daniel Aldama, Brenden Riddle
**Team repository:** https://github.com/kaitlinalbey/food-bank

> This is a classroom prototype. It uses fictional food banks, fictional donors and public demo passwords. Do not enter real donor, client or staff information, and do not run it on a public network.


## 1. Overview

The system has two kinds of processes:

- a **central API** (`server.py`), which owns the SQLite database and enforces every business rule, and
- three **food-bank nodes** (`node.py`), one per food bank. Each node is a separate Flask website that staff use in a browser. A node never opens the central database. It asks the API for everything.

The sample setup has three fictional food banks (Central, Northside and Westside Food Pantry), 48 catalog items, 200 stock batches and a few example transfers. The web interface is labelled "Food Bank Database".

Google Firebase was used to deploy this website.

## 2. Problem and purpose

Food banks often have too much of one item and not enough of another, while a food bank a few miles away has the opposite problem. Finding a partner usually takes phone calls and emails, and short-dated food can expire while that happens.

This project gives each food bank a shared view of where extra stock is. It also gives them a controlled way to request, approve, ship and receive transfers. For the course, the main goal was to build separate communicating processes and handle the problems that come with that: network failures, retries, two users changing the same data at once, and keeping stock counts correct.

## 3. Main features


## 4. System architecture


## 5. Technologies used

| Part | Technology |
| --- | --- |
| Language | Python 3.10+ (tested with 3.12 and 3.13) |
| Web framework | Flask 3, for both the API and the nodes |
| Templates | Jinja2, server-rendered HTML with one stylesheet (no JavaScript framework) |
| Database | SQLite (Python standard library) |
| Node-to-API communication | HTTP and JSON with Python's `urllib` |
| Testing | Python `unittest`, plus scripts that start the real processes |
| Containers (optional) | Docker and Docker Compose |

Flask as the only third-party dependency (`requirements.txt`).

Firebase for Final Deployment

## 6. Starting the application

**Firebase Deployment and commands**

This project utilizes a multi-service serverless architecture hosted on Google Cloud Run and routed through Firebase App Hosting:
* **Database API Backend (`server.py`):** Handles the core database logic and API endpoints
* **UI Frontend (`node.py`):** Serves visual HTML, Css, and connects to the API backend

**Website Link**
https://food-bank-dc.web.app

**What was used to install through terminal**
Install the Google Cloud CLI and Firebase CLI inside your workspace terminal:
```bash
 Install GCloud CLI (if working in Codespaces)
curl -sSL https://sdk.cloud.google.com | bash && exec -l $SHELL

 Authenticate both CLIs
gcloud auth login --no-launch-browser
gcloud config set project food-bank-dc
firebase login --no-localhost


## 7. User roles and permissions

All permission checks happen in the central API. The node only hides controls the user cannot use. An administrator creates accounts on the Administration page, and the *Add a user* form offers all six roles.

| Role | What it can do |
| --- | --- |
| `viewer` | Read-only access to its own bank |
| `driver` | Read-only (there is no separate driver task screen) |
| `staff` | Edit its own bank's inventory, request and process transfers, and record donations and waste |
| `dispatcher` | Request and process transfers, manage drivers and vehicles, and assign transport. Cannot edit inventory. |
| `manager` | Everything staff can do, plus approve physical counts, set storage capacity and review delivery discrepancies |
| `admin` | Everything a manager can do, plus system-wide tasks: create banks and users, issue and close recalls, run the test lab, and use the Administration and System status pages |

Users can only change data that belongs to their own bank. Other banks' pages show only what those banks have available to share.


## 8. Future improvements

- Replace the single SQLite database with a replicated database (for example PostgreSQL with a standby) to remove the single point of failure.
- Add HTTPS, a password-change and reset flow, and per-IP login throttling.
- Use real addresses and road distance for matching, and weight or volume for capacity.
- Add pagination and a dedicated task screen for drivers.
- Allow more operations (such as transfer actions) to be queued while offline.

