Bella Vista Salon – User Stories and Acceptance Criteria

Course: EGN 475
Assignment: Week 2 – Assignment 2.1
Project: Bella Vista Salon Appointment Booking System
Option: B – Bella Vista Salon, Coral Gables

Project Description

Bella Vista Salon Appointment Booking System will help salon clients book appointments and help salon staff organize and manage daily appointments.

Persona 1: Maria Rodriguez – Salon Client
Role: Salon Client
Goals: View salon services, find available appointment times, and book appointments easily.
Frustrations: Waiting on phone calls and difficulty finding available appointments.
Technology Comfort: High.
Persona 2: Sofia Martinez – Salon Receptionist
Role: Salon Receptionist
Goals: Manage appointments, confirm bookings, and organize the daily schedule.
Frustrations: Manual scheduling, phone calls, and appointment conflicts.
Technology Comfort: Medium.
User Stories
Story 1: View Salon Services

Priority: MUST

User Story:

As a salon client, I want to view available salon services and their descriptions, so that I can choose the service I need.

Acceptance Criteria 1:

Given salon services are available, when I open the services page, then the system displays each service's name, description, and price.

Acceptance Criteria 2:

Given no salon services are available, when I open the services page, then the system displays a message saying that no services are currently available.
Story 2: View Available Appointment Times

Priority: MUST

User Story:

As a salon client, I want to see available appointment times for a selected service and date, so that I can choose a convenient time.

Acceptance Criteria 1:

Given I select a service and a valid date within salon business hours, when I view appointment times, then the system displays times that do not conflict with existing appointments.

Acceptance Criteria 2:

Given an appointment time is already booked, when I view available times for that date, then the booked time is not displayed as available.
Story 3: Book an Appointment

Priority: MUST

User Story:

As a salon client, I want to book an appointment by selecting a service, date, and time, so that I can schedule my salon visit.

Acceptance Criteria 1:

Given I have selected a service, date, and available time, when I submit the booking form, then the system saves my appointment and displays a booking confirmation.

Acceptance Criteria 2:

Given a required field is missing or the selected time is no longer available, when I submit the booking form, then the system displays an error and does not save the appointment.
Story 4: View My Appointments

Priority: MUST

User Story:

As a salon client, I want to view my upcoming and previous appointments, so that I can keep track of my salon visits.

Acceptance Criteria 1:

Given I am viewing my account, when I open My Appointments, then the system displays my appointment service, date, time, and status.

Acceptance Criteria 2:

Given I have no appointments, when I open My Appointments, then the system displays a message saying that no appointments are available.
Story 5: View Staff Calendar

Priority: MUST

User Story:

As an authorized salon receptionist, I want to view the salon's daily appointment calendar, so that I can organize and manage client bookings.

Acceptance Criteria 1:

Given I am logged in with an authorized staff account, when I open the staff calendar, then the system displays appointments with the client's name, service, date, time, and status.

Acceptance Criteria 2:

Given I am not logged in with an authorized staff account, when I try to open the staff calendar, then the system denies access.
Story 6: Confirm Appointments

Priority: MUST

User Story:

As an authorized salon receptionist, I want to confirm pending appointments, so that clients and staff know which bookings are approved.

Acceptance Criteria 1:

Given an appointment has a pending status, when an authorized receptionist clicks Confirm, then the appointment status changes to Confirmed.

Acceptance Criteria 2:

Given an appointment is already canceled or completed, when a receptionist attempts to confirm it, then the system does not allow the status to change.
Story 7: Cancel Appointments

Priority: SHOULD

User Story:

As a salon client, I want to cancel my upcoming appointment, so that I can manage changes to my schedule.

Acceptance Criteria 1:

Given I have an upcoming appointment that is not completed or canceled, when I select Cancel Appointment, then its status changes to Canceled.

Acceptance Criteria 2:

Given I try to cancel an appointment that belongs to another client, when I submit the cancellation, then the system denies the request.
Story 8: Complete Appointments

Priority: SHOULD

User Story:

As an authorized salon receptionist, I want to mark an appointment as completed, so that the salon can keep accurate records of finished appointments.

Acceptance Criteria 1:

Given an appointment is confirmed and its scheduled time has passed, when an authorized receptionist selects Mark as Completed, then its status changes to Completed.

Acceptance Criteria 2:

Given an appointment is canceled or still pending, when a receptionist attempts to mark it as completed, then the system does not allow the status to change to Completed.
Priorities Summary
MUST: Stories 1, 2, 3, 4, 5, and 6.
SHOULD: Stories 7 and 8.
COULD: None.
Project Scope

The prototype will focus on viewing services, booking appointments, viewing appointments, managing the staff calendar, confirming appointments, canceling appointments, and completing appointments.
