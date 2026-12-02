# Support and useful bug reports

For installation, server-distribution and documentation problems, use
[oswarm issues](https://github.com/emeraldcoastsystemsgroup/oswarm/issues).
For an individual public application, use
[application catalog issues](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/issues)
and name the package folder. The [support website](https://oswarm.ai/support/)
is another entry point.

For a suspected security vulnerability, follow [SECURITY.md](../SECURITY.md)
rather than opening a public report with exploit details or credentials.

## Include enough to reproduce the failure

Copy this outline into your issue:

```text
What I tried to do:
What I expected:
What actually happened, including the exact error:
Steps to reproduce:
Operating system and CPU architecture:
Installation method (Docker installer, local Kubernetes, Terraform, other):
Server /version response and image tag:
Application package/version and catalog commit, if relevant:
Orbit, browser and desktop-program versions, if relevant:
Approximate time and timezone of the failure:
Relevant redacted log excerpt:
```

Include only the relevant log excerpt. Remove passwords, API keys, bearer tokens,
cookies, database connection strings and personal records. Do not attach
`runtime.env`, `postgres.env`, a database dump or your full browser profile.

For a documentation issue, include the page URL, the step that was unclear or
unavailable, and what you needed to accomplish. A reference to a private checkout
or unavailable source command is a documentation defect worth reporting.

For status, version and logs commands, see [everyday operations](operations/everyday.md).
For a first diagnosis, see [troubleshooting](troubleshooting.md).
