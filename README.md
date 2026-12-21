# Awesome Spring Boot

Trace configuration precedence for a service timeout.

## Decision

Compare a packaged default with a profile override and a command-line argument for the same key. Start with one active profile and inspect the resolved value in a context test. An explicit zero should survive if the property permits it.

## Reading path

1. [Read property source ordering](https://docs.spring.io/spring-boot/reference/features/external-config.html)
2. [Select an active profile](https://docs.spring.io/spring-boot/reference/features/profiles.html)
3. [Test the resulting context](https://docs.spring.io/spring-boot/reference/testing/index.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def timeout(default, profile=None, cli=None):
    return next(x for x in (cli, profile, default) if x is not None)

assert timeout(30, 10, 0) == 0
assert timeout(30, 10) == 10
assert timeout(30) == 30
```

## Limitations

Three ordered sources only. Environment variables, imports, test overrides and relaxed binding can change the outcome. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
