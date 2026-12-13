# Email Test Cases
**A public answer key for email tools · by [emails.help](https://emails.help)**

A missing MX record, an explicit refusal of email, and a DNS timeout can look identical in a dashboard. They call for three different answers.

### Try a case

A DNS lookup succeeds, returns no MX records, and returns an IPv4 address. What should your checker report?

**Expected:** An SMTP sender can try the address directly. Whether a mailbox accepts mail remains unknown. See [RFC 5321 §5.1](https://www.rfc-editor.org/rfc/rfc5321#section-5.1).

### Case index

| ID | Scenario | Expected interpretation |
| --- | --- | --- |
| [MX-001](https://www.rfc-editor.org/rfc/rfc7505#section-3) | Explicit refusal | Domain declares it accepts no mail. |
| [MX-002](https://www.rfc-editor.org/rfc/rfc5321#section-5.1) | No MX, address available | Attempt implicit MX delivery to the address. Acceptance is unknown. |
| [MX-003](https://www.rfc-editor.org/rfc/rfc5321#section-5.1) | A route is published | A mail route is published. Existence of an individual mailbox is unknown. |
| [MX-004](https://www.rfc-editor.org/rfc/rfc5321#section-5.1) | Lookup timed out | Temporary lookup failure. Retry later; domain status is unknown. |
| [MX-005](https://www.rfc-editor.org/rfc/rfc5321#section-5.1) | Parent has MX, subdomain has nothing | No mail route for team.example.test. The parent domain's MX does not apply to a subdomain. |
| [MX-006](https://www.rfc-editor.org/rfc/rfc5321#section-5.1) | Subdomain has its own address, parent has MX | Attempt implicit MX delivery to team.example.test's own address, not the parent's MX. Acceptance is unknown. |
| [AUTH-001](https://support.google.com/mail/answer/81126) | Authenticated mail in spam | Authentication passed. The observed placement is spam; the filter’s reason cannot be inferred from authentication alone. |

### Use the fixtures

Open `cases.json`. Supply the recorded input to your checker offline, then compare its conclusion with the expected interpretation. Equivalent wording is fine. The DNS records are synthetic; no network or mailbox access is needed. AUTH-001 illustrates an observed outcome with identifying details removed. This collection makes no claims about which tools pass.

### Suggest a case

Include a minimal synthetic input, an expected answer, one conclusion the input cannot support, and a primary reference. Omit personal addresses and raw message headers.

### Licence

The cases are licensed under [CC BY 4.0](LICENSE): use and adapt them, including in commercial tools, with credit to [emails.help](https://emails.help). `python3 scripts/validate.py` checks the cases and this index; CI runs it on every pull request.
