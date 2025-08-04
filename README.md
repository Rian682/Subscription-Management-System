Subscription Management System

A Django web app that lets users subscribe to plans, view and cancel their subscriptions, and logs USD→BDT exchange rates in the background using Celery and Redis.

Features

* User registration, login, logout
* Subscription plans (Basic, Standard, Premium)
* My Subscription page with days left and cancel-in-place
* Admin interface for managing plans, users, subscriptions, exchange logs
* Periodic background task fetching USD→BDT rates every 10 minutes
* Token-authenticated REST API for subscribe/cancel/list and real-time exchange lookup

Quick Setup (Local)

1. Navigate to the folder containing manage.py.

2. (Optional) Create & activate a virtual environment:
   python -m venv env
   On macOS/Linux: source env/bin/activate
   On Windows PowerShell: env\Scripts\Activate.ps1

3. Install dependencies:
   pip install -r requirements.txt

4. Apply database migrations:
   python manage.py migrate

5. Create a superuser for the admin:
   python manage.py createsuperuser

6. Start Redis on localhost:6379:
   redis-server

7. Run the Django development server:
   python manage.py runserver

8. Start the Celery worker:
   celery -A SMS worker --loglevel=info --pool=solo

9. Start the Celery beat scheduler:
   celery -A SMS beat --loglevel=info
   
10. Open your browser:
    App:  [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
    Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)



API Endpoints (require Authorization: Token \<YOUR\_TOKEN>)
POST /api/subscribe/  Body: { "plan\_id": \<plan\_id> }  Creates a new subscription
GET  /api/subscriptions/                         Lists your subscriptions
POST /api/cancel/     Body: { "subscription\_id": <id> } Cancels an active subscription
GET  /api/exchange-rate/?base=USD\&target=BDT    Fetches and logs the latest exchange rate

Examples

1. Obtain a token:
   curl -X POST [http://127.0.0.1:8000/api-token-auth/](http://127.0.0.1:8000/api-token-auth/) -H "Content-Type: application/json" -d '{"username":"youruser","password":"yourpass"}'
2. Subscribe to plan #2:
   curl -X POST [http://127.0.0.1:8000/api/subscribe/](http://127.0.0.1:8000/api/subscribe/) -H "Authorization: Token \<YOUR\_TOKEN>" -H "Content-Type: application/json" -d '{"plan\_id":2}'
3. List subscriptions:
   curl -X GET [http://127.0.0.1:8000/api/subscriptions/](http://127.0.0.1:8000/api/subscriptions/) -H "Authorization: Token \<YOUR\_TOKEN>"
4. Cancel a subscription:
   curl -X POST [http://127.0.0.1:8000/api/cancel/](http://127.0.0.1:8000/api/cancel/) -H "Authorization: Token \<YOUR\_TOKEN>" -H "Content-Type: application/json" -d '{"subscription\_id":1}'
5. Real-time exchange rate:
   curl -X GET "[http://127.0.0.1:8000/api/exchange-rate/?base=USD\&target=BDT](http://127.0.0.1:8000/api/exchange-rate/?base=USD&target=BDT)" -H "Authorization: Token \<YOUR\_TOKEN>"

