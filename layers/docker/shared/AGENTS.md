## Images

- `just build-docker` builds each `Dockerfile` from the repository's root as `<project>:dev`,
  starts it, and waits until its `HEALTHCHECK` passes.
- A base image is pinned by its digest.
