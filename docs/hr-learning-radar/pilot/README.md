# HR Learning Radar — Personal Pilot

## Pilot decision
- Pilot owner: Britto Ambrose (account email supplied in the ChatGPT conversation; deliberately not committed to this public repository).
- Pilot window: 1 January–31 March 2027.
- Registration scope: FREE events only.
- Time zone: Asia/Kolkata (IST).
- Initial interests: HR leadership, HR operations, talent acquisition, learning & development, people analytics, HR technology, AI in HR, future of work.
- Calendar target: the pilot user's own Google Calendar, after explicit OAuth authorization.

## Important status
This file records the agreed pilot scope. It does not mean that registrations have been submitted, Google OAuth has been completed, or calendar events have been created.

## Personal-first implementation

The first operational pilot should run under the user's control, using the existing self-hosted n8n and a local Playwright browser worker. This avoids putting personal credentials into a public GitHub repository or a public static website.

1. **Profile** — collect and confirm name, email, professional interests, location, language, preferred event format and availability. Keep the profile in a private local store, not in this public repository.
2. **Discovery** — read the published HR Learning Radar data and identify entries whose price notes indicate free. Re-check the organiser's registration page before attempting registration.
3. **Eligibility and deduplication** — check event date, availability, eligibility, required fields, timezone and whether the user is already registered.
4. **Approval queue** — present the event, organiser, date/time, price evidence and registration URL. Only proceed after the user approves the batch or individual event.
5. **Registration** — use an official API where available; otherwise use browser automation. Stop for CAPTCHA, OTP, email verification, payment, or any unexpected sensitive field. Never bypass access controls.
6. **Confirmation** — record success only when a confirmation page, confirmation email, or provider record proves registration. A submitted form alone is not confirmation.
7. **Calendar** — after confirmed registration, create a private event on the user's Google Calendar using Google OAuth. Store the Google event ID to prevent duplicates. Include source URL and registration status in the description.
8. **Audit** — record timestamps, result, evidence reference, errors and any manual intervention. Do not store passwords or OTPs in the ledger.

## Registration statuses
- discovered
- needs_review
- approved
- registration_in_progress
- confirmation_pending
- registered
- calendar_added
- registration_failed
- waitlisted
- cancelled
- attended

## Safety and privacy
- Never commit personal email, passwords, OAuth tokens, cookies, or provider credentials to GitHub.
- Google sign-in must use OAuth; do not collect a Google password.
- Keep browser profiles and provider sessions on the user's own device.
- Do not submit a registration or send an email without explicit approval.
- Only free events are in scope. If a page asks for payment, stop and mark it as out of scope.
- If a site asks for CAPTCHA, OTP, identity verification or unusual personal data, pause and request the user's direct intervention.
- Each user in the future public product must have an isolated profile, OAuth grant, registration ledger and calendar connection.

## Three-month success measures
- Number of free events discovered and verified
- Number approved for registration
- Number successfully registered with evidence
- Number added to Google Calendar
- Registration failure reasons
- Attendance and usefulness feedback

## Public multi-user path
The public GitHub Pages site remains a static catalogue. A later public launch requires a separately hosted authenticated backend, per-user data isolation, OAuth token storage, consent screens, abuse controls, audit logs and a secure job queue. No personal pilot credentials should be reused as shared application credentials.
