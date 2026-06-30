# Sandbox security

AI-generated code is untrusted code. It may read files, open network connections, fork processes, mine secrets, or exploit runtime/container vulnerabilities.

The MVP provides a Docker pytest runner that uses a temporary directory, temporary workspace mount, non-root user, dropped capabilities, no-new-privileges, PID/memory/CPU limits, a timeout, and `--network none`. The application defaults to a local runner for testability; production-like use should enable Docker sandboxing with `LLM_SONAR_USE_DOCKER_SANDBOX=true`.

## Limitations

- Docker is isolation, not a perfect security boundary.
- The local runner is unsafe for untrusted code.
- Resource limits vary by host platform.
- Static analyzers cannot prove code is safe.
- Future versions should add hardened images, seccomp/AppArmor profiles, non-root users, stronger filesystem isolation, queues, and disposable workers.


## Sandbox image

Build the sandbox image before enabling Docker evaluation:

```bash
docker build -f Dockerfile.sandbox -t llm-sonar-sandbox:latest .
```

The API does not enable Docker sandboxing by default because local development environments often do not expose the Docker socket to the application container.
