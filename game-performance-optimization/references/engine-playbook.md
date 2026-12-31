# Engine playbook

These are starting points, not mandatory settings. Read the documentation for the installed engine version and active pipeline, then verify on the target build. Avoid introducing a heavy dependency for a single measurement.

## Unity (Built-in, URP, HDRP)

- Attach Profiler to a development Player on the target device. Start with CPU Timeline, Rendering, GPU where supported and Memory; use Frame Debugger for draw/state inspection. Avoid Deep Profiling until needed because it changes overhead. Examine main/render thread stalls, GC allocations and asset lifetime; measure in the Player again.
- Determine whether draw submission or shader/fill cost dominates before batching. Compare SRP Batcher, instancing and static batching only where supported and beneficial; static batching can duplicate geometry. Reuse materials and meshes; avoid per-frame object creation and repeated searches. Apply object pools only to bounded, frequently reused objects with state reset.
- For old/iGPU hardware prefer a suitable lightweight pipeline/preset if it fits the existing project; do not migrate render pipelines without approval. Reduce expensive optional shadows, additional real-time lights and post effects only when implicated by measurements. Test baked lighting, LODGroup, occlusion and resolution scaling. Keep collision/navigation geometry independent of visual LOD.
- For large levels profile additive scene or Addressables loads and release asset references correctly; measure peak memory during transitions. Unload only after ensuring shared dependencies still have owners. For Web builds check both Unity heap and browser-side memory rather than relying on download size.

Official docs: [Unity 6 profiling](https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-profiling-applications.html), [draw-call method choice](https://docs.unity3d.com/6000.0/Documentation/Manual/optimizing-draw-calls-choose-method.html), [Web memory](https://docs.unity3d.com/6000.0/Documentation/Manual/webgl-memory.html).

## Unreal Engine

- Start with `stat unit` to inspect overall, Game, Draw and GPU times. Follow with Unreal Insights traces for CPU threads, allocations, streaming and network; use GPU profiling tools where supported. Distinguish idle/wait time from actual work. Close traces promptly and limit trace duration.
- Compare scalability settings and shadow/light/post effects through measured frame captures. Lumen, Nanite and Virtual Shadow Maps can be expensive or unavailable on some devices; test alternatives for the project and target hardware, not blanket disabling. For dense vegetation and repeated props, compare instanced components, static meshes, LOD and HLOD. Use simpler distant animation/collision representations only with correctness checks.
- World Partition/HLOD/Data Layers can bound active world regions. Check streaming-source ranges, actor dependencies, preload/eviction, real traversal speed and transition spikes. A cell system alone does not guarantee lower memory if references keep actors loaded.
- Profile game server separately using realistic active player/entity counts. Use whichever relevance/replication system the project already supports; test important events, reconnects and persistence.

Official docs: [Performance profiling](https://dev.epicgames.com/documentation/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine), [Stat commands](https://dev.epicgames.com/documentation/unreal-engine/stat-commands-in-unreal-engine), [Unreal Insights](https://dev.epicgames.com/documentation/unreal-engine/unreal-insights-in-unreal-engine), [World Partition](https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine).

## Godot

- Run profiler from Debugger for script and physics workload, use monitors and visual profiler where supported for rendering. Confirm the same exported build on desired hardware. Compare rendering methods (Compatibility, Mobile, Forward+) only where supported; changing methods may alter lighting and shader compatibility.
- Compare visibility ranges/HLOD and imported mesh LOD, MultiMesh for many repeated assets, baked lighting and occlusion. Test transparency/overdraw and long shadow ranges. Keep player-near detail and readability.
- Bound node update and physics work. Group spatial queries, use limited-frequency updates only for noncritical distant systems and avoid allocations in repeated callbacks. Check collision correctness and camera behavior after changes. Use background loading where supported, but keep scene tree mutations and rendering API operations on the appropriate thread.
- For streamed regions, keep resource references bounded. Test repeated entrance/exit and memory after reload.

Official docs: [Profiler](https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html), [3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html), [Visibility ranges](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html).

## WebGL/browser games

- Measure real browser playback, including cold and cached startup, frame timings, JS main-thread work, browser process memory, GPU usage if available, request sizes and time to first input. Use browser DevTools performance/network/memory recordings. Inspect console and context-loss errors.
- Cap device pixel ratio/internal render scale according to a reversible quality tier; keep CSS layout and HUD/input mapping independent of render scale. Prefer batching/instanced drawing, mipmaps and supported compressed textures when measured beneficial. Avoid unnecessary readbacks/synchronous queries; cache reusable GPU allocations and release resources on teardown. Query capabilities; browser/driver support varies.
- Use progressive loads, request cancellation, bounded decode caches, and budget work across frames. Distinguish transfer size from decoded memory; e.g. an uncompressed RGBA8 2048x2048 texture costs 16 MiB before mipmaps and overhead. Mip chains can add roughly a third for square textures. Rendering targets, depth buffers, multisampling and temporary decode buffers are additional.
- Do not depend on GPU timer queries or memory metrics that are unsupported. Use actual frame pacing and label missing GPU timing. Pause optional work on hidden tabs, resume safely, and handle context loss. Test low-memory devices, browser differences and tab suspension.

Official docs: [MDN WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices), [Web performance](https://developer.mozilla.org/en-US/docs/Web/Performance).
