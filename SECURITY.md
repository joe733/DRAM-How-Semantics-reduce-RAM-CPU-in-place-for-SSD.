# Security Policy

This repository contains proprietary research and public-safe implementation scaffolding. Treat security issues, suspected leaks, and integrity concerns as confidential.

## Private disclosure

Do not open a public issue for vulnerabilities, secrets, private research details, or exploit paths.

Use an existing private channel to contact Joe Smith and/or Fiduci Group. Include:

- repository name and affected path;
- a concise description of the issue;
- reproduction steps, if safe to share;
- observed impact;
- whether any secret, credential, private ontology, unreleased method, or proprietary material may be exposed.

## Do not include

- live credentials, API keys, session tokens, cookies, SSH keys, private keys, or personal data;
- exploit code beyond the minimum needed for safe reproduction;
- private semantic expansion details not already intentionally published;
- screenshots containing account, device, or infrastructure identifiers unless necessary and redacted.

## Supported security posture

- No secrets in source control.
- No public enabling disclosure of private semantic internals.
- No networked workflow should exfiltrate repository contents.
- CI permissions should be read-only unless a workflow explicitly needs more.
- Public material should remain non-enabling where the repository says it is non-enabling.

## Response expectations

Security reports will be reviewed on a best-effort basis. This repository is research/proposal material and not a certified safety, emergency, aviation, spaceflight, medical, or critical-infrastructure product.
