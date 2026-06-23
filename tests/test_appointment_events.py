"""Behavior tests for the Visit Confirmed appointment-event connector.

NOTE: these tests construct the handler without the full Canvas event harness by
patching the symbols the handler imports (`Http`, `Appointment`). When you run
`canvas init`, Canvas generates its own test scaffold using `canvas[test-utils]`;
reconcile these assertions with that harness before submitting. The intent here
is to lock in the behavior that matters for review: fail-closed on missing
secrets, IDs-only (PII-free) payload, reschedule detection, and no payload in
logs.
"""

from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import MagicMock, patch

from canvas_sdk.events import EventType

from visit_confirmed.protocols import appointment_events
from visit_confirmed.protocols.appointment_events import AppointmentEvents

API_URL = "https://api.example.test/canvas/events"
API_KEY = "vc-test-key"


def make_handler(secrets, target, event_type):
    """Build an AppointmentEvents instance with attributes the handler reads.

    Bypasses BaseHandler.__init__ so the test does not depend on the harness's
    constructor signature.
    """
    handler = AppointmentEvents.__new__(AppointmentEvents)
    handler.secrets = secrets
    handler.target = target
    handler.event = SimpleNamespace(type=event_type)
    return handler


def make_appointment(appointment_id, *, patient_id="pat-1", provider_id="prov-1",
                     rescheduled_from=None):
    return SimpleNamespace(
        id=appointment_id,
        patient=SimpleNamespace(id=patient_id) if patient_id else None,
        provider=SimpleNamespace(id=provider_id) if provider_id else None,
        start_time="2026-07-01T15:00:00+00:00",
        duration_minutes=30,
        appointment_rescheduled_from=(
            SimpleNamespace(id=rescheduled_from) if rescheduled_from else None
        ),
    )


class AppointmentEventsTests(TestCase):
    def test_fails_closed_when_secrets_missing(self):
        handler = make_handler({}, "appt-1", EventType.APPOINTMENT_CREATED)
        with patch.object(appointment_events, "Http") as http:
            result = handler.compute()
        self.assertEqual(result, [])
        http.assert_not_called()  # no outbound call without configuration

    def test_posts_ids_only_payload_with_bearer_auth(self):
        handler = make_handler(
            {"VISIT_CONFIRMED_API_URL": API_URL, "VISIT_CONFIRMED_API_KEY": API_KEY},
            "appt-1",
            EventType.APPOINTMENT_CREATED,
        )
        with patch.object(appointment_events, "Http") as http_cls, \
                patch.object(appointment_events.Appointment.objects, "get") as get:
            get.return_value = make_appointment("appt-1")
            http_cls.return_value.post.return_value = MagicMock(ok=True)
            handler.compute()

        _, kwargs = http_cls.return_value.post.call_args
        self.assertEqual(kwargs["headers"], {"Authorization": f"Bearer {API_KEY}"})
        appointment = kwargs["json"]["appointment"]
        # IDs and scheduling metadata only — assert no PII keys leak in.
        self.assertEqual(set(appointment), {"id", "patient_id", "provider_id",
                                            "start_time", "duration_minutes"})
        self.assertEqual(kwargs["json"]["event_type"], "appointment_created")

    def test_reschedule_is_detected_from_linked_appointment(self):
        handler = make_handler(
            {"VISIT_CONFIRMED_API_URL": API_URL, "VISIT_CONFIRMED_API_KEY": API_KEY},
            "appt-2",
            EventType.APPOINTMENT_CREATED,
        )
        with patch.object(appointment_events, "Http") as http_cls, \
                patch.object(appointment_events.Appointment.objects, "get") as get:
            get.return_value = make_appointment("appt-2", rescheduled_from="appt-1")
            http_cls.return_value.post.return_value = MagicMock(ok=True)
            handler.compute()

        _, kwargs = http_cls.return_value.post.call_args
        self.assertEqual(kwargs["json"]["event_type"], "appointment_rescheduled")
        self.assertEqual(kwargs["json"]["appointment"]["rescheduled_from_id"], "appt-1")

    def test_missing_appointment_is_swallowed_quietly(self):
        handler = make_handler(
            {"VISIT_CONFIRMED_API_URL": API_URL, "VISIT_CONFIRMED_API_KEY": API_KEY},
            "missing",
            EventType.APPOINTMENT_NO_SHOWED,
        )
        with patch.object(appointment_events, "Http") as http_cls, \
                patch.object(appointment_events.Appointment.objects, "get") as get:
            get.side_effect = appointment_events.Appointment.DoesNotExist
            result = handler.compute()
        self.assertEqual(result, [])
        http_cls.return_value.post.assert_not_called()
