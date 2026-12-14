# Contributing

Use [GitHub Issues](https://github.com/Cisco-Talos/razorback-common-m4/issues) to report a bug
or propose a change. Include the relevant platform and dependency versions,
the behavior you expected, and a minimal reproduction. Use the private channel
in [SECURITY.md](SECURITY.md) for vulnerabilities.

Follow the existing style and keep changes focused. In a pull request, explain
the change, link the issue when applicable, and list the checks you ran.

## Development and tests

Run `autoreconf` or the repository bootstrap script in a consuming checkout
such as [Razorback C SDK](https://github.com/Cisco-Talos/razorback-sdk-c), then run
`./configure` and build it. Cover the platforms or configure branches affected
by the change.

Use synthetic fixtures for reproductions. Keep credentials, private hostnames,
and customer data out of source, fixtures, logs, and issue attachments. Retain
the repository's [license terms](LICENSE) and preserve third-party license and
copyright notices. Identify the source and redistribution terms of any new
third-party code or fixtures.

In a Git checkout, run `python3 scripts/check_license_headers.py` to check source
notices. Record inherited, generated, and non-commentable exceptions in
[`scripts/license-header-exceptions.txt`](scripts/license-header-exceptions.txt)
with their provenance. See the [Code of Conduct](CODE_OF_CONDUCT.md) for
community expectations.
