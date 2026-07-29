# Visit Confirmed Appointment Reminders and No-Show Recovery

## What it does

Visit Confirmed turns every appointment in Canvas into a two-way conversation
with the patient. When an appointment is booked, rescheduled, cancelled, or
marked as a no-show, this plugin notifies the Visit Confirmed platform, which
then reaches the patient over SMS and voice to confirm the visit, answer their
questions, and rebook them when needed, without a staff member placing a call.

## Problem it solves

Keeping appointments confirmed and filling cancellations is manual work today. A
cancellation becomes a task for the front desk to call back. A no-show becomes a
reminder for someone to follow up. Confirmations go out as one-way reminder
texts that nobody is on the other end to answer, so when a patient replies "can
I move it to Thursday?" the message sits in a queue until a human gets to it.
Visit Confirmed replaces that callback queue with an AI agent that holds the
whole conversation and books the new time, so cancelled slots get re-filled and
no-shows get recovered automatically.

## Who it's for

Scheduling coordinators and front-desk staff who own appointment confirmation
and rebooking, and the providers whose cancelled or no-showed visits need to be
filled. It is specialty-agnostic and works for any practice that schedules
appointments in Canvas.

## How to install

```
canvas install visit_confirmed
```

After installing, open the plugin's settings page and set the two variables
under **Configuration options** below. You will also connect your Canvas
instance to Visit Confirmed with a one-time FHIR authorization, so Visit
Confirmed can read patient contact details directly. Those details are never
sent by this plugin.

## Configuration options

Set these on the plugin settings page after install
(`<emr_base_url>/admin/plugin_io/plugin/<plugin_id>/change/`):

| Variable | Required | Description |
|---|---|---|
| `VISIT_CONFIRMED_API_URL` | required | The events endpoint for your Visit Confirmed account, provided during onboarding. |
| `VISIT_CONFIRMED_API_KEY` | required | The API key for your Visit Confirmed account. Sent as a `Bearer` token on every request. |

Both are marked sensitive and are write-only once saved. If either is unset the
plugin fails closed: it logs an error and makes no outbound call.

## How it works

The handler responds to `APPOINTMENT_CREATED`, `APPOINTMENT_CANCELED`, and
`APPOINTMENT_NO_SHOWED`. For each event it sends Visit Confirmed a small JSON
payload containing only the appointment id, patient id, provider id, start time,
and duration. It sends **no patient names, phone numbers, emails, or clinical
data**. A create that links back to a prior appointment is reported as a
reschedule. Visit Confirmed resolves contactable patient details through your
Canvas FHIR connection under its BAA, then runs the outreach.

## Privacy

This plugin transmits only Canvas resource identifiers and scheduling metadata,
and it does not log patient data. All patient contact and conversation handling
happens in Visit Confirmed, which operates under a Business Associate Agreement
with your practice.

## Screenshots

A patient confirming a Canvas appointment over two-way SMS, with a question
answered along the way. The conversation goes out in the practice's name, and a
patient who needs a new time is handed to staff rather than booked automatically:

![Two-way SMS thread confirming a Canvas appointment, sent in the practice's name](docs/canvas-appointment-confirmation.png)

The image is generated from [`docs/canvas-appointment-confirmation.source.html`](docs/canvas-appointment-confirmation.source.html),
so it can be re-rendered when the flow changes. It is an illustration of the
conversation, not a capture of real patient data.

## About Visit Confirmed

Visit Confirmed is an AI scheduling agent that confirms, reschedules, and
rebooks patient appointments over SMS and voice.
[visitconfirmed.com](https://visitconfirmed.com/)

## License

MIT. See [LICENSE](../LICENSE).
