# pong

![pong-demo](assets/pong-demo.avif)

Which AWS region is actually closest to you? `pong` pings all 33 of them at once and shows a live, self-sorting latency table right in your terminal.

## Features

- Concurrent HTTP `HEAD` probes across 33 AWS regions, all driven by one event loop
- Live TUI table, always sorted by lowest average latency
- Rolling `min / avg / max / stddev / p95 / p99` via fixed-capacity ring-buffer percentiles
- Optional warmup so the numbers settle before you read them

Statistics use the latest 128 successful probes per region. `Last` shows `--` when a probe fails; its previous statistics remain visible, and the region moves below regions with successful readings. The sample count tracks all successful probes since warmup ended.

## Build and run

Needs [Blood](https://github.com/anomalyco/blood) 0.0.19.

```bash
blood pkg fetch
blood build pong.main -o target/pong
./target/pong               # start pinging
./target/pong --warmup 5    # let pings settle for 5s first
./target/pong --help
```

Quit with `q` or `Ctrl-C`. Prebuilt binaries (Linux x86_64 / aarch64, macOS aarch64) ship on each release.

Each request has a two-second timeout. Quitting restores the terminal and drops whatever is still in flight.

## How it works

Every second, each region gets a `HEAD` at `https://dynamodb.<region>.amazonaws.com/ping` (DynamoDB's health endpoint makes a conveniently ubiquitous latency target). One event loop owns all the connections, and DNS lookups run in the background so the closest region doesn't wait for the slowest lookup.

The first ping to a region also pays for the TCP and TLS handshake, so `pong` drops that reading and pings again straight away.

Written in Blood, which can model check code. Each region's lookup, ping and retry cycle is a small function with no I/O (`src/probe.blood`), and `blood test` walks all 20 states it can reach to prove:

- a region never has two pings in flight
- it gives up after 3 failed tries
- a handshake is never recorded when a retry could avoid it
- it never gets stuck, as long as timers fire, and lookups and requests finish or time out

The proof covers that function only. The networking, TLS and drawing around it are tested the normal way.

## Security

Blood is pre-alpha and its TLS code hasn't been audited. `pong` only sends empty `HEAD` requests to AWS and throws the replies away, but keep that in mind before you reuse any of this.

It trusts one Amazon root certificate built into the binary, the one that signs every region today (loading the whole macOS store takes half a second). If that check fails, it loads your system's store and tries again.
