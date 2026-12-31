---
name: game-performance-optimization
description: Profile and optimize 3D games for low-end PCs and integrated GPUs in Unity, Unreal Engine, Godot, and WebGL. Use when frame times, stuttering, memory pressure, long loads, large worlds, crowded multiplayer scenes, or weak hardware threaten playability, while preserving gameplay and visual identity.
---

# Game performance optimization

Optimize a measured bottleneck, not a list of graphics settings. Preserve behavior, artwork, accessibility, saves and multiplayer correctness.

## 1. Establish a target and baseline

- Inspect the project, engine/version, render pipeline/backend, target build, existing tests and quality presets. Do not change the engine or graphics API just to get a better benchmark.
- Record minimum CPU/GPU, dedicated versus shared GPU memory, usable system RAM, OS, driver, display resolution, power mode and the intended FPS. If minimum hardware is unspecified, propose an explicit representative tier (e.g. 8 GiB RAM with an integrated GPU) and a 30 FPS floor; do not claim support until measured.
- Convert the FPS goal to frame budget: 30 FPS = 33.33 ms; 60 FPS = 16.67 ms. Agree a tail-latency target and headroom for the OS, browser and other apps; there is no universal polygon or RAM limit.
- Use a representative fixed scene/save, seed, camera route, player count and input script; capture startup, ordinary play and worst-case streaming/combat/crowds. Run at least three matched samples where feasible, after warm-up for steady-state data. Keep cold-load tests separate.
- Profile a target-device development build; use a matching release build for final benchmarks. Do not compare editor measurements to release results. Note profiler overhead, frame cap, VSync, thermal state, resolution scaling and background load.
- Gather per-frame timings (median, p95, p99, seconds spent stalled), CPU main/render threads, GPU timing where supported, memory peak/steady state and allocation churn, loading latency, draw calls, triangles and active simulation/network counts where useful. Mark unavailable metrics unavailable.

## 2. Locate the bottleneck

Read [engine-specific guidance](references/engine-playbook.md) for the actual project. Use one controlled experiment at a time and restore it if it does not help.

- **GPU:** compare identical runs at different internal rendering resolutions. If GPU time falls sharply, investigate fill rate, overdraw, expensive materials, lights, shadows and post-processing. If vertex workload dominates, inspect LODs and visibility.
- **CPU:** inspect main/render thread timelines, spikes, allocations, scripting, animation, physics, traversal and draw submission. Distinguish actual work from synchronization/idle waits.
- **Memory/streaming:** inspect peak resident/committed memory, asset lifetimes, CPU/GPU copies, texture/mesh allocations, cache behavior, paging and allocation spikes at scene transitions. On an iGPU, GPU allocations contend with system RAM; do not add shared GPU memory twice when accounting totals.
- **Network/server:** measure latency, jitter, bandwidth per client, entity counts and server tick workload separately from client frame time. Do not change authority, collision rules or gameplay update rates to disguise a bottleneck.
- If thermals, a cap or VSync explain the result, report the constraint rather than declaring a false bottleneck.

## 3. Implement the least disruptive improvement

Prioritize changes that reduce unnecessary work without hurting fidelity: cull invisible work, reuse assets, avoid repeated allocations, bound caches, budget asynchronous loads, batch compatible draws, and simplify distant detail. Measure each change before combining it with others.

- Expose justified optional quality tiers; keep existing high-quality options and make text/HUD readable at all settings. Keep near-camera silhouettes, character identity, animation timing and collision consistent.
- Use LODs, occlusion, instancing or batching only when CPU/GPU measurements support them; they trade different resources and may increase memory, overdraw or reduce culling effectiveness.
- Stream bounded world cells/assets with preload and unload hysteresis plus cancellation and per-frame work limits. Test teleport, fast traversal, backtracking, repeated scene changes and failure recovery.
- Use spatial interest management, relevance filtering, delta snapshots and interpolation where suitable for multiplayer. Keep important server-authoritative events reliable, verify correctness under lag/loss, and do not render every client's whole world.
- Keep changes reversible; preserve source models, textures, settings and saved games. Do not silently reduce features, disable security, remove content, force OS changes, disable paging or terminate other applications.

## 4. Verify and report

Use [benchmark protocol](references/benchmark-protocol.md) for repeatable samples. For CSV containing one positive frame duration per row in a column named `frame_ms`, the bundled standard-library script can summarize captures without loading engine tooling:

```sh
python scripts/frame_report.py before.csv after.csv --target-fps 30
```

Run the script from this skill directory or reference its full path. It does not collect traces, identify GPU/CPU causes, run a game or certify compatibility. It reports descriptive statistics and deltas; use engine profiler evidence for attribution.

- Re-run the identical scenarios with matched settings, including worst case. Compare several trials; do not select the fastest run.
- Validate gameplay, input timing, hit/collision behavior, multiplayer, visual appearance, UI, persistence, loading and error handling. Confirm preset changes are intentional.
- Report device/build/config; before/after frame times, tail latency, memory and bottleneck evidence; changes and their trade-offs; pass/fail against explicit targets; remaining limits and tests not run.
- Never claim an FPS increase from code edits or a synthetic fixture alone. If the target machine is unavailable, deliver a provisional optimization and a reproduction plan, not a guarantee.
