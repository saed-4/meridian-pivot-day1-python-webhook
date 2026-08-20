# Meridian Pivot — Assignment 1

## Learning & Blocker Journal

**Tool:** Webhooks
**Language used:** Python
**Date:** 18 August 2026
**Time:** 4:00 PM – 6:00 PM
**Duration:** 2 hours

---

## 4:00 PM — Started

I started the solo recon by choosing Webhooks as the unfamiliar technology I wanted to learn.

My goal was to understand how a webhook works and build a small inventory synchronization prototype using Python.

The prototype goal was:

```text
Fake Warehouse
      ↓
Inventory Update
      ↓
Python Webhook
      ↓
Update Local Stock
      ↓
Return Success
```

I decided not to connect this prototype to the Northstar Support Dashboard yet because this was my individual learning task.

---

## 4:10 PM — Initial Research

I started researching what a webhook is and how it is different from polling.

I learned that a webhook allows one system to send information to another system when an event happens.

For the inventory example, the warehouse can notify my application when stock changes instead of my application repeatedly asking the warehouse for updates.

I also learned that webhooks commonly use HTTP POST requests and that the information can be sent as JSON.

---

## 4:25 PM — Understanding the Inventory Sync

I tried to understand how the webhook would fit into an inventory synchronization service.

The basic idea I understood was:

```text
Warehouse
    ↓
Stock changes
    ↓
Webhook
    ↓
Inventory Sync Service
    ↓
Stock Cache
    ↓
Support System
```

For example, if the warehouse changes SKU-1001 from 20 units to 17 units, the webhook should send that information to my application.

My application should then update its local stock information.

---

## 4:40 PM — Python Setup

I decided to use Python for the prototype.

When I first tried to run the Flask application, I received this error:

```text
ModuleNotFoundError: No module named 'flask'
```

I initially did not understand why Flask was missing because Python itself was working.

I investigated the Python installation being used by my terminal.

I discovered that one of the Python installations was:

```text
C:\msys64\ucrt64\bin\python.exe
```

This Python installation did not have pip available.

The terminal returned:

```text
No module named pip
```

This became my first major blocker.

---

## 5:00 PM — Fixing the Python Environment

I found another Python installation on my computer:

```text
C:\Users\ThinkPad\AppData\Local\Programs\Python\Python314\python.exe
```

I used this Python installation to install the required packages.

I installed:

```text
Flask
Requests
```

I then ran the application using the same Python installation where the packages were installed.

This fixed the Flask import problem.

### What I learned from this blocker

I learned that having Python installed does not necessarily mean that every Python package is available to every Python installation.

The Python interpreter and the environment where packages are installed need to match.

---

## 5:20 PM — Flask Webhook Server

After fixing the Python environment, I started the Flask application.

The server successfully started at:

```text
http://127.0.0.1:5000
```

The Flask application was now able to receive HTTP requests.

This was my first successful step toward creating the webhook.

---

## 5:35 PM — Building the Inventory Update

I created a simple local inventory containing products such as:

```text
SKU-1001 = 20
SKU-1002 = 15
SKU-1003 = 8
```

I created an inventory update function so that the webhook could change the quantity of a product.

The idea was:

```text
Current:
SKU-1001 = 20

New warehouse update:
SKU-1001 = 17

After synchronization:
SKU-1001 = 17
```

---

## 5:45 PM — Testing the Webhook

I created a test script that acts like a fake warehouse.

It sends an HTTP POST request containing:

```text
SKU: SKU-1001
Quantity: 17
```

The request was sent to:

```text
POST /webhook/inventory
```

The webhook successfully processed the request.

The result was:

```text
Status: 200

Inventory updated successfully.

SKU-1001 = 17
```

This was the main success point of my prototype.

---

## 5:55 PM — Reviewing the Result

I reviewed the prototype and confirmed that the webhook was doing more than simply receiving a request.

The request actually changed the local inventory value.

The complete flow was:

```text
Fake Warehouse
      ↓
HTTP POST
      ↓
Flask Webhook
      ↓
Read JSON
      ↓
Update Inventory
      ↓
SKU-1001 = 17
      ↓
Success Response
```

This helped me understand what an inventory syncing service actually does.

---

## 6:00 PM — End of Session

### Final Result

The mini-prototype successfully received an inventory update through a Python webhook and updated the local inventory.

Initial value:

```text
SKU-1001 = 20
```

Webhook update:

```text
SKU-1001 = 17
```

Final value:

```text
SKU-1001 = 17
```

The webhook returned HTTP status:

```text
200
```

### What I Learned

I learned that a webhook allows another system to notify my application when something happens.

I also learned the difference between polling and webhooks.

Polling would require my service to repeatedly ask the warehouse for changes.

A webhook allows the warehouse to send the change to my service.

I also learned how a Python Flask application can receive a POST request and process JSON data.

### Main Blocker

My biggest blocker was the Python environment. Flask was not available in the Python interpreter I was initially using.

I had to identify which Python installation was being used and then install the required packages using the correct Python installation.

### Current Limitations

The prototype is still basic.

It currently uses local memory rather than a real database and does not yet include production-level webhook security, retry handling, or persistent storage.

### Next Learning Areas

The next things I would like to understand are:

* Webhook verification
* Duplicate webhook events
* Retry handling
* Error handling
* Persistent inventory storage
* How this could be connected to the Northstar Support Dashboard

**Prototype status:** Working
