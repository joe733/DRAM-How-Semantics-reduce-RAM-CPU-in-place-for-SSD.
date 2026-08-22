# Repository Hardening Notes

This file records the security posture added at repository level.

## Added controls

- `SECURITY.md` for private vulnerability disclosure and proprietary leakage handling.
- `.github/CODEOWNERS` assigning review ownership to `@joe733`.
- `.github/dependabot.yml` for weekly GitHub Actions and Python dependency checks where manifests exist.
- `.github/workflows/security-check.yml` for read-only obvious secret-pattern scanning.

## Recommended GitHub settings

The connector used to add these files cannot directly modify repository settings. In GitHub, enable the following manually where available:

1. **Private repository** for proprietary work, unless public disclosure is intentional.
2. **Branch protection** on the default branch:
   - require pull request before merge;
   - require at least one approving review;
   - require CODEOWNERS review;
   - dismiss stale approvals after new commits;
   - block force pushes;
   - block branch deletion.
3. **Secret scanning** and **push protection**.
4. **Dependabot alerts** and **Dependabot security updates**.
5. **Actions permissions:** read-only by default; disable third-party actions unless explicitly trusted.
6. **Rulesets:** require signed commits if suitable for the workflow.
7. **Pages:** disable unless the static public surface is intentionally published.

## Operational boundary

Do not commit:

- private semantic ontologies;
- API keys or credentials;
- personal data;
- unpublished patent-enabling material;
- raw device identifiers or logs containing sensitive infrastructure details.
