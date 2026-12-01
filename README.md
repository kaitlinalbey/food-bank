# Food Bank Management System

A distributed computing course project that lets several food banks track their own inventory, find shortages and surpluses, and move food between each other. Each food bank runs its own web application node, and every node talks to one central REST API over HTTP and JSON.

**Team:** Kaitlin Albey, Alec Fox, Corey Rodgers, Daniel Aldama, Brenden Riddle
**Team repository:** https://github.com/kaitlinalbey/food-bank/backend-rewrite

**Live Demo:** https://food-bank-dc.web.app

> This is a classroom prototype. It uses fictional food banks, fictional donors and public demo passwords. Do not enter real donor, client or staff information, and do not run it on a public network.


## 1. Project Overview

Food banks can experience shortages of certain supplies while other nearby locations have extra inventory. Without a shared can connected system that allows for better communication and awareness of other banks, supplies can be wasted.

This project provides a shared platform where food banks can:
* Track their own inventory
* identify shortages and surplus of their own stores
* Share that information with surrounding food banks
* Request, approve, and complete trades with other food banks in the system
  
## 2. Main features
* A dashboard that provides an overview of the food banks inventory, shortages surplus, pending transfers, and notifications
* Inventory management to view, update, sort, and monitor supplies at the food bank
* Supply matching that compares shortages at one food back with avalible surplus at another location
* Food transfers to allow banks to request and accept/decline trades
* Offline Synchronization for stores to continue to update certain changes locally and queued until online again 

## 4. System architecture
This website uses a centralized API with separate food bank nodes
* Central API
* Food Bank Nodes
* Database
* Communication
All shared inventory and transfer operations go through the API


## 4. User roles and permissions

The application supports 6 roles;

| Role | What it can do |
| --- | --- |
| `viewer` | Read-only access to its own bank |
| `driver` | Read-only (there is no separate driver task screen) |
| `staff` | Edit its own bank's inventory, request and process transfers, and record donations and waste |
| `dispatcher` | Request and process transfers, manage drivers and vehicles, and assign transport. Cannot edit inventory. |
| `manager` | Everything staff can do, plus approve physical counts, set storage capacity and review delivery discrepancies |
| `admin` | Everything a manager can do, plus system-wide tasks: create banks and users, issue and close recalls, run the test lab, and use the Administration and System status pages |

Access restriction are enforced by the central API.

## 5. Technology Used
* Python
* Flask
* HTML
* Css
* JavaSript
* Jinja2
* SQLite
* HTTP
* JSON
* Token based authentication
* Docker/Docker Compose
* Google Cloud Run
* Firebase App Hosting


## 6. Demo

Demo accounts 
| Role | Username | Password |
| --- | --- |---|
|staff| staff |demo123|
| Administator | admin |admin123|

**Firebase Deployment and commands**

**Website Link**
https://food-bank-dc.web.app

This project is deployed using Google Cloud Run and Firebase App Hosting 

* **Database API Backend:** the central REST API runs as a separate Cloud Run Service
* **UI Frontend :** The web application runs on Cloud Run servive
* **Hosting:** Firebase App Hosting provides the public website and routes requests to the frontend service without the need to compile on a coding terminal 



## 8. Future improvements

- Replace the single SQLite database with a replicated database (for example PostgreSQL with a standby) to remove the single point of failure.
- Add HTTPS, a password-change and reset flow, and per-IP login throttling.
- Use real addresses and road distance for matching, and weight or volume for capacity.
- Add pagination and a dedicated task screen for drivers.
- Allow more operations (such as transfer actions) to be queued while offline.

## 9. Screenshots of pages and login

*Login*

![Login page](docs/screenshots/Fb0.png)

*Dashboard*

![Dashboard](docs/screenshots/Fb1.png)

*My inventory*

![My inventory](docs/screenshots/Fb2.png)

*Edit inventory*

![Edit inventory](docs/screenshots/fb3.png)

*Supply matching*

![Supply matching](docs/screenshots/Fb4.png)

*Transfers*

![Transfers](docs/screenshots/Fb5.png)

*Food Bank Tracker*

![Food Bank Tracker map](docs/screenshots/Fb6.1.png)

![Food Bank Tracker selected location](docs/screenshots/Fb6.2.png)

*Accessibility*

![Accessibility settings with light appearance](docs/screenshots/Fb7.1.png)

![Accessibility settings with dark appearance](docs/screenshots/Fb7.2.png)

*Offline synchronization*

![Offline synchronization](docs/screenshots/Fb8.png)
