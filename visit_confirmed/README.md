![Visit Confirmed](https://www.visitconfirmed.com/logo.png)

# Visit Confirmed — Appointment Confirmation & Rebooking

## What it does

Visit Confirmed turns every appointment in Canvas into an autonomous, two-way
conversation with the patient. When an appointment is booked, cancelled, or
marked as a no-show, this plugin notifies the Visit Confirmed platform, which
then reaches the patient over SMS and voice to confirm the visit, answer
questions, and reschedule or rebook when needed — without a staff member placing
a single call.

## Problem it solves

Today, keeping appointments confirmed and filling cancellations is manual work.
A cancellation becomes a task for the front desk to call back; a no-show becomes
a banner and a reminder to someone to follow up; confirmations go out as
one-way reminder texts that no one is on the other end to answer. Patients reply
"can I move it to Thursday?" and the message sits until a human gets to it.
Visit Confirmed replaces that queue of human callbacks with an AI agent that
holds the whole conversation and books the new time, so cancellations get
re-filled and no-shows get recovered automatically.

## Who it's for

Scheduling coordinators and front-desk staff who own appointment confirmation
and rebooking, and the providers whose cancelled or no-showed visits need to be
filled. It is specialty-agnostic — any practice that schedules appointments in
Canvas.

## How to install

```
canvas install visit_confirmed
```

After installing, open the plugin's settings page and set the two secrets under
**Configuration** below. You will also connect your Canvas instance to Visit
Confirmed (a one-time FHIR authorization) so Visit Confirmed can read patient
contact details directly — those details are never sent by this plugin.

## Configuration

Set these on the plugin settings page after install:

- `VISIT_CONFIRMED_API_URL` — the events endpoint for your Visit Confirmed
  account (provided during onboarding).
- `VISIT_CONFIRMED_API_KEY` — the API key for your Visit Confirmed account. Sent
  as a `Bearer` token on every request. If either secret is unset, the plugin
  does nothing (it fails closed).

## How it works

The handler responds to `APPOINTMENT_CREATED`, `APPOINTMENT_CANCELED`, and
`APPOINTMENT_NO_SHOWED`. For each event it sends Visit Confirmed a small JSON
payload containing only the appointment id, patient id, provider id, start time,
and duration — **no patient names, phone numbers, emails, or clinical data**. A
create that links back to a prior appointment is reported as a reschedule. Visit
Confirmed resolves contactable patient details through your Canvas FHIR
connection under its BAA, then runs the outreach.

## Privacy

This plugin transmits only Canvas resource identifiers and scheduling metadata,
and it does not log patient data. All patient contact and conversation handling
happens in Visit Confirmed, which operates under a Business Associate Agreement
with your practice.

<!-- TODO before submission: replace the line below with a real embedded
     screenshot of the Visit Confirmed dashboard or a confirmed-appointment
     view. The open-source publishing checklist REQUIRES at least one embedded
     still image (a logo or a link to a video does NOT satisfy it). -->
![Visit Confirmed appointment confirmation in action](https://www.visitconfirmed.com/screenshots/canvas-confirmation.png)

## About Visit Confirmed

Visit Confirmed is an AI scheduling agent that confirms, reschedules, and
rebooks patient appointments over SMS and voice. [visitconfirmed.com](https://www.visitconfirmed.com/)
