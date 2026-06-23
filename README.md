# visitconfirmed-canvas-medical

The Visit Confirmed plugin for [Canvas Medical](https://www.canvasmedical.com/),
built on the Canvas SDK. It forwards appointment lifecycle events to Visit
Confirmed, which runs AI-driven SMS/voice confirmation and rebooking.

This is a **standalone, public, open-source** package — separate from the main
(private) Visit Confirmed Django application. It targets the Canvas runtime
(Python 3.11/3.12) and is intended for submission to the Canvas extensions
catalog via a PR to [`Medical-Software-Foundation/canvas`](https://github.com/Medical-Software-Foundation/canvas).

The published listing's description lives in [`visit_confirmed/README.md`](visit_confirmed/README.md);
this file is developer/build notes.

## Layout

```
visit_confirmed/                 # the plugin package (matches CANVAS_MANIFEST name)
  CANVAS_MANIFEST.json           # components, secrets, FHIR scopes -> feeds the catalog
  README.md                      # public catalog listing (publishing-checklist compliant)
  protocols/
    appointment_events.py        # BaseHandler: forwards APPOINTMENT_* events to VC
tests/
  test_appointment_events.py     # behavior tests (reconcile with `canvas init` scaffold)
pyproject.toml
```

## Develop

```
pip install canvas              # Canvas CLI (Python 3.11 or 3.12)
canvas init                     # OPTIONAL: regenerate the official scaffold, then
                                # overlay this handler/manifest/README + reconcile tests
```

## Install to a Canvas instance

```
canvas install visit_confirmed
```

Then set `VISIT_CONFIRMED_API_URL` and `VISIT_CONFIRMED_API_KEY` on the plugin
settings page.

## Before submitting to the catalog

- [ ] Replace the placeholder image in `visit_confirmed/README.md` with a real
      **embedded screenshot** (the publishing checklist rejects logos and video
      links).
- [ ] Confirm `sdk_version` in `CANVAS_MANIFEST.json` matches the current SDK.
- [ ] Reconcile `data_access.read` scopes (`Appointment`, `Patient`) with the
      SDK's accepted scope vocabulary.
- [ ] Reconcile tests with the `canvas[test-utils]` harness; run `/wrap-up` for
      structure, mypy, and >=90% branch coverage.
- [ ] Decide repo home (e.g. a Visit Confirmed GitHub org) and set the public
      `githubUrl` referenced by the submission.
- [ ] Confirm with Canvas: (a) PHI-over-HTTP posture for a connector that posts
      IDs only, and (b) whether `canvas/gtm-extensions` is the right home for a
      branded listing vs. a generic reference plugin.
```
