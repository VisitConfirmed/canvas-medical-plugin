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

- [ ] Optional: swap in a real product screenshot if one exists that does not
      show stale or identifiable data. The current image is an illustration.

Resolved:

- `sdk_version` stays `0.1.4`. It tracks the manifest schema, not the CLI
  version, and is what `canvas init` emits and what every merged reference
  plugin declares.
- Reviewed against the catalog repo's `CLAUDE.md` plugin checklist, not just
  `REVIEW.md`. That surfaced the missing `entered_in_error` filter and the
  missing `select_related`, both now fixed.

- The listing screenshot is `visit_confirmed/docs/canvas-appointment-confirmation.png`,
  rendered from the committed `.source.html` beside it via headless Chrome:
  `chrome --headless=new --force-device-scale-factor=2 --window-size=1000,700 --screenshot=...`.
  It reuses the SMS copy already vetted on the `/integrations/canvas/` landing
  page, so it carries no write-back claim and keeps the practice (never Visit
  Confirmed) as the visible sender. No logo is embedded: the publishing
  checklist does not count one, and the compliant reference plugin
  (`missed-appointment-notifications`) ships a screenshot only.
- Tests run against the real SDK: mypy clean under `mypy.ini`, 6 tests passing,
  100% branch coverage, `canvas validate` loading the handler in the sandbox.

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
