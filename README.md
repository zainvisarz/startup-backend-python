# Startup Backend Assignment

## Project name

Startup Backend

## Introduction

This is the backend part of my startup website.

In the first assignment I made the website using HTML, CSS and JavaScript.

In this assignment I added a backend using Python and Flask.

The backend can save user details and contact messages.

## Tools used

Python

Flask

TinyDB

Flask CORS

## Database used

I used TinyDB for this project.

TinyDB is a simple non relational database.

It stores data in a JSON file called db.json.

## Features added

The user can register for the waitlist.

The user can login.

The user details can be read.

The user details can be updated.

The user can be deleted.

A message can be sent from the contact page.

Messages can be read.

Messages can be updated.

Messages can be deleted.

## Routes made

### Basic routes

GET /

This checks if the backend is running.

GET /test-db

This checks if the database is working.

### Message routes

POST /message

This creates a new message.

GET /message/:id

This reads messages sent by one user.

PUT /notes/:id

This updates a message.

DELETE /message/:id

This deletes a message.

### User routes

POST /auth/register

This creates a new user.

POST /auth/login

This logs in a user.

GET /auth/:id

This reads one user.

PUT /auth/:id

This updates one user.

DELETE /auth/:id

This deletes one user.

## How to run the project

First install the packages.

```bash
pip install -r requirements.txt
```

Then run the app.

```bash
python app.py
```

The backend will run on port 5000.

## Testing

I tested the routes using terminal commands.

The message route was tested by creating a message and then reading it again.

The user route was tested by registering a user and then logging in.

## WebSocket bonus

The normal backend routes are completed.

I will try the WebSocket version in another branch called ws.

## WebSocket branch

I also attempted the WebSocket bonus in a separate branch called ws.

In this branch I used Flask SocketIO.

I added a WebSocket event called update_message.

This can update a message without using the normal PUT route.