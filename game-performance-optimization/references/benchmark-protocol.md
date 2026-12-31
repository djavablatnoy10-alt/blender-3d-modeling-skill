# Reproducible low-end benchmark

## Capture sheet

Fill these fields, once for every distinct scenario/preset:

| Field | Value |
| --- | --- |
| Build ID, engine version | |
| OS, driver, browser if applicable | |
| CPU/GPU, integrated or discrete | |
| Usable system RAM and measured available RAM before run | |
| Resolution, render scale, graphics quality | |
| Frame cap/VSync, power mode, background workload | |
| Scene/save/seed/route, player count, network conditions | |
| Warm-up duration and measurement duration | |
| Target FPS, p95 limit and memory headroom | |
| Profiler/recorder and trace availability | |

Suggested initial scenarios: cold boot to interactive, 60-second representative steady route, dense gameplay, fast world traversal, repeated load/unload and multiplayer at target concurrency. Keep cold/warm trials separate and avoid accidental thermal bias. Run at least three matched repetitions if possible, alternating order to reduce drift. Use a safe representative memory budget with OS/browser headroom; do not attempt to consume all physical memory.

## Frame metrics

Capture raw per-frame durations in milliseconds (not an averaged FPS stream), with one header named `frame_ms`. Preserve source profiler export and convert only as needed. The helper supports UTF-8 CSV with optional BOM and additional columns. Blank lines are skipped by the CSV reader; an explicit invalid duration is rejected. A sample:

```csv
frame_ms
16.5
17.2
50.1
```

- Average throughput = 1000 / mean frame duration, not the average of per-frame reciprocals.
- p95/p99 use nearest-rank percentiles; lower is better. Report sample count and the number/percentage of frames slower than budget; long stalls matter even when average FPS is good.
- A short run cannot establish sustained performance; tail percentiles become noisy with small sample counts. Match a real time window and use several samples; frame counts may differ in equally long runs.
- Engine-specific frame duration semantics vary (present-to-present, update, render or instrumented frame time); compare the same metric and source.
- Memory: report steady/peak and post-stress recovery, noting total process memory vs heap vs GPU estimates. For shared graphics RAM, avoid double counting. An increase in cached memory is not alone proof of a leak; observe growth across repeated cycles and retained objects.
- Multiplayer: report server tick duration and missed ticks, per-client bandwidth, RTT/jitter, loss, active entity count, interpolation and correctness. Report test topology and number of real/simulated clients.

## Change log and result table

| Scenario | Metric | Before | After | Target | Evidence |
| --- | --- | --- | --- | --- | --- |
| steady | p95 frame ms | | | | |
| dense | p99 frame ms | | | | |
| traversal | frames > budget | | | | |
| all | peak resident memory | | | | |
| boot | time to interactive | | | | |
| multiplayer | server p95 tick ms | | | | |

Summarize each matched repetition and compare median across repetitions, while retaining the worst sample; avoid pooling tails across unrelated workloads. Record regression checks for controls, physics, camera, visibility, UI, texture quality, persistence and networking. Note any quality setting difference, and do not label it as a like-for-like optimization. If measurement is unavailable, report unknown and provide an exact reproduction path, never invented numbers.
