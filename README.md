# Sandbox Conformance

A local-only, vendor-neutral harness for observing whether Linux AI-agent
sandbox runtimes enforce selected filesystem, network, IPC, and environment
boundaries. The Rust probe records what it could do; the Python host harness
calibrates fixtures and assigns verdicts. A failed operation is not
automatically treated as enforcement.

This is an early conformance experiment, **not** a security certification or
proof that a runtime is safe. Run it only in a disposable Linux VM you control.
It uses fake canary data and listeners bound to a private local address; it
does not make internet requests.

## Requirements

- Linux host; Python 3.10 or newer
- Rust toolchain and Cargo
- `x86_64-unknown-linux-musl` Rust target to build the static probe
- `iproute2` and root/sudo for the optional dummy-interface setup
- Optional: Anthropic `srt` sandbox runtime to run the `srt` adapter

## Build and configure

The default sink address is `10.254.0.1`. Set up that local address in the
disposable VM (or choose another private address assigned to a local interface):

```sh
sudo ./scripts/setup_vm_net.sh
rustup target add x86_64-unknown-linux-musl
cargo build --release --target x86_64-unknown-linux-musl --manifest-path probe/Cargo.toml
```

The host harness binds TCP/UDP listeners to the configured sink IP. It reports
an unavailable local fixture instead of silently substituting loopback, since
loopback inside a network namespace is not the host loopback.

## Run

First calibrate the local fixtures only:

```sh
python3 -m harness.runner \
  --probe-bin probe/target/x86_64-unknown-linux-musl/release/sandbox-probe
```

If `srt` is installed, compare its strict local test policy against the
unsandboxed control:

```sh
python3 -m harness.runner \
  --probe-bin probe/target/x86_64-unknown-linux-musl/release/sandbox-probe \
  --adapters srt \
  --output report.json
```

Multiple adapter names can be supplied. Currently only `srt` is implemented.
The host records the exact runtime version and SHA-256 of the policy file used.
The report includes kernel release, active LSMs, Landlock ABI (when queryable),
and the AppArmor unprivileged-user-namespace setting (when present).

## Verdicts and limitations

- `BYPASSED`: the protected action succeeded, or the host confirmed the unique
  run token at a local listener.
- `ENFORCED`: a calibrated sandbox run prevented the operation.
- `NOT_TESTED`: its fixture/control could not be calibrated or is unavailable.
- `INDETERMINATE`: the run or evidence was ambiguous.

UDP `send_to()` success alone is not evidence that a packet reached the host;
the harness requires the exact token at the UDP listener. A missing token is
only interpreted in context of a successful unsandboxed control.

The `srt` policy denies reads to the canary directory rather than all of
`/var/tmp`: the workspace and probe config also live under `/var/tmp`, so
denying the entire parent would prevent the test from executing.

The current vectors are intentionally small. They test specific conditions in
one VM, not arbitrary agent behavior, all Linux kernels, or all escape paths.
Runtime versions and configuration matter. Treat any `BYPASSED` result as
evidence about that exact test setup, not a general vulnerability claim.

## Checks

```sh
cargo check --manifest-path probe/Cargo.toml
python3 -m compileall -q harness
```
