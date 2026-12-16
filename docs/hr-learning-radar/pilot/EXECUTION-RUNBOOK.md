# HR Learning Radar — execution and launch runbook

Last checked: 16 December 2026

## Workstream status

| Workstream | Status | Evidence / blocker |
|---|---|---|
| Public catalogue | Complete | GitHub Pages deploy succeeded; current source is docs/hr-learning-radar/index.html |
| Pilot scope | Complete | Free events only; 1 Jan–31 Mar 2027; Asia/Kolkata |
| Pilot specification | Complete | pilot/README.md |
| Registration ledger schema | Prepared | pilot/registration-ledger-template.csv |
| Google Calendar connector visibility | Verified | A calendar named franklinjjoe@gmail.com is available, timezone Asia/Kolkata |
| Calendar conflict baseline | Checked | One existing event returned for Jan–Mar 2027; 5 Jan 2027, 22:00–22:45 IST |
| Application-owned Google OAuth | Not configured | Requires a Google Cloud OAuth client and an authorized redirect URI |
| Local Playwright runtime | Not connected to this execution environment | The user's local machine/browser and n8n instance cannot be controlled from this GitHub connection |
| Provider registrations | Not started | Requires event-by-event verification, user approval, and an operational browser worker |
| Calendar writes from the product | Not started | Do not confuse ChatGPT's connected calendar access with OAuth authorization granted to the new product |
| Multi-user public backend | Not deployed | Requires backend hosting, database, secret storage, auth and isolation controls |

## Parallel execution workstreams

### A. Catalogue and eligibility
- Treat the existing 108 listings as leads, not verified registration inventory.
- Revisit each organiser's event page.
- Only classify as eligible when the organiser's page explicitly confirms free registration.
- Record source URL, evidence checked date, timezone, registration deadline and restrictions.
- Exclude paid, member-only, expired, cancelled, waitlisted and ambiguous-price listings from automatic registration.
- De-duplicate by provider event ID or canonical event URL.

### B. Identity and Google Calendar
- Use Google OAuth; never collect a Google password.
- For the first local pilot, configure a Google Cloud project, enable Google Calendar API, create a Web application OAuth client and add the exact local redirect URI shown by the runtime.
- Request only the calendar event scope needed for creating/updating the user's events, plus OpenID/email identity scopes.
- Request offline access only if unattended calendar sync is required; encrypt refresh tokens at rest.
- Use a separate OAuth client for development and production.
- The connected ChatGPT Google Calendar integration is not the application's OAuth grant.

### C. Registration execution
- Use official provider APIs where offered.
- Otherwise launch a headed Playwright browser using the user's own browser profile/session.
- Never commit browser cookies, storage state, passwords, OTPs or refresh tokens.
- Stop and request direct user action for CAPTCHA, OTP, email verification, payment, unusual personal-data requests or unclear consent.
- Never claim registration succeeded until confirmation evidence is captured.
- Maintain idempotency so retries do not create duplicate registrations.

### D. Calendar reconciliation
- Only create a calendar event after registration is confirmed.
- Convert event timezone using the organiser's stated timezone, not an assumed timezone.
- Check conflicts and duplicates before writing.
- Save Google Calendar event ID in the ledger.
- Use private event visibility by default; include the organiser's URL and confirmation status.

### E. Multi-user public launch
- Keep the static GitHub Pages frontend separate from the authenticated backend.
- Use per-user identity, profile, OAuth tokens, registration queue and ledger.
- Encrypt secrets, isolate tenants at every data query, rate-limit jobs and maintain an audit log.
- Add account deletion, Google disconnect/revocation, privacy notice and consent history.
- Add provider-specific automation only after test fixtures and failure handling exist.

## Immediate execution blockers

1. No connection to the user's local n8n or Playwright runtime is exposed in this session. The local browser extension was unavailable, so no local workflow can be installed or run from here.
2. No Google Cloud OAuth client ID/secret or application redirect URI has been configured. The calendar connector available in ChatGPT is not a substitute for the product's own OAuth grant.
3. The 108 catalogue records have not all been re-verified against organiser pages. Do not bulk-register from the catalogue's price labels alone.
4. No registrations have been submitted. No calendar events have been created for webinars.

## Definition of done for the personal pilot

- Google OAuth identifies the signed-in account as franklinjjoe@gmail.com.
- User profile is stored locally/private, not in this public repo.
- The 108 leads are classified using organiser evidence.
- The user approves the free-event batch.
- Registration attempts have captured confirmation evidence or explicit failure reasons.
- Only confirmed registrations create private calendar events.
- Duplicate checks pass and the ledger reconciles to the calendar.
- A test report covers success, CAPTCHA, OTP, unavailable event, already-registered, time-zone conversion, duplicate and calendar conflict cases.
