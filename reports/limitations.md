# Limitations And Next Improvements

## Current Limitations

- The sandbox is a timeout-bounded subprocess runner, not a container, VM, or syscall-level isolation layer.
- Structural checks use explicit path and pattern rules, so they demonstrate verifier design rather than complete malware resistance.
- The task suite contains one repair task, so it measures a narrow capability slice.
- Hidden tests are copied into a temporary workspace during verification, while structural checks block obvious oracle access attempts.
- The adversarial set is curated and small.

## Next Improvements

- Add containerized execution with a read-only task root and isolated hidden-test mount.
- Add a second task that stresses stateful debugging or multi-file edits.
- Add a partial-credit ladder for incomplete but behaviorally meaningful repairs.
- Add baseline runs from one or two coding agents and store their transcripts separately from verifier outputs.
- Add stricter static checks for imports, filesystem reads, and network access.
