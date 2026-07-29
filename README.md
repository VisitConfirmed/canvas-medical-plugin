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
  CANVAS_MANIFEST.json           # components, variables, FHIR scopes -> feeds the catalog
  README.md                      # public catalog listing (publishing-checklist compliant)
  docs/                          # images embedded by the listing README
  handlers/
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

Submission target: `extensions/visit-confirmed/` in
[`Medical-Software-Foundation/canvas`](https://github.com/Medical-Software-Foundation/canvas),
per its [`CONTRIBUTING.md`](https://github.com/Medical-Software-Foundation/canvas/blob/main/CONTRIBUTING.md)
(fork and PR). Review criteria are in that repo's `REVIEW.md`.

- [ ] **Add `visit_confirmed/docs/canvas-appointment-confirmation.png`** and
      `visit_confirmed/docs/visit-confirmed-logo.png`. The listing README embeds
      both. The screenshot is required: the publishing checklist rejects logos
      and video links, so a logo alone does not satisfy it.
- [ ] Confirm `sdk_version` in `CANVAS_MANIFEST.json` matches the current SDK.
- [ ] Reconcile tests with the `canvas[test-utils]` harness; run `/wrap-up` for
      structure, mypy, and >=90% branch coverage.

Resolved:

- `data_access.read` now declares `Staff`, which the handler needs for
  `appointment.provider.id`. Scope/code mismatch is a blocking review finding.
- `components.handlers` and `variables` (with `sensitive: true`) replace
  `components.protocols` and the deprecated `secrets` key. Both validated
  against the CLI's official `manifest_schema.py`.
- Repo home is this public repo. Branded vendor listings are accepted in
  `Medical-Software-Foundation/canvas`: see `extensions/nabla`, which carries
  vendor logo, marketing copy, and a vendor-account requirement. The
  `gtm-extensions` question is moot.
```
