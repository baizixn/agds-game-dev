# Meta plugin routing for Quest development

For engineering work targeting Meta Quest or Horizon OS VR/MR, using the installed Meta VR plugin is required. This covers implementation, diagnosis, code review, performance work, builds, and device validation. Confirm the target from the approved task and actual project; generic Unity `.meta` files, a historical Quest mention, or an unrelated platform do not establish a Quest target. For mixed-platform work, apply this route to the Quest-specific part.

## Discover and use the current installation

1. Resolve the Meta plugin from the current host's available skills and tools. Read its actual verification-first skill before platform claims or affected implementation; the known entry is `meta-vr:hz-quest-verify-first`. Then read the relevant installed specialist skill for the actual engine, SDK, device, profiling, simulator, or store task. Follow the plugin's current authoritative-document verification workflow, using its available documentation tools or documented fallback. Installation alone is not use or verification.
2. Resolve installed paths and skill names from that live catalog, not a developer's cache directory, an old chat, or a fixed package version. If the known entry was renamed or split, inspect the installed descriptions and source to identify its successor; do not invent an alias or invoke a removed entry. Do not load the entire plugin catalog into the task.
3. For Unity, also use the host's available Unity workflow when applicable. Meta supplies platform-specific guidance and tools; it does not replace the actual project's engine version, architecture, input/state ownership, tests, or AGDS engineering responsibilities.
4. If the plugin, required entry, or verification tools cannot be accessed, report the precise missing prerequisite and leave the dependent Quest claim, implementation, or validation unresolved. Continue independent work that does not rely on it. Use an installer only within existing installation authority; otherwise request that specific installation or connection. Never claim the plugin was used by substituting remembered guidance.

## Updates and evidence

When an installation or relevant entry changes, re-resolve the affected skills and tools and repeat the affected bounded check before relying on earlier evidence. Record the plugin version when exposed (otherwise `unknown`), actual skill entries read, relevant project engine/SDK versions, authoritative sources consulted, and checks actually run in the game's existing task evidence. Do not invent a new tracking system or turn this into an automatic update service.

For example, the inspected Meta 2.0.0 catalog contains `hz-xr-simulator-install-and-configure` and `hz-xr-simulator-control`; the earlier `hz-xr-simulator-setup` entry is absent. This is a migration example, not a pinned version or a permanent routing table. Resolve the current successor for the requested operation.

Keep source/document checks, tool availability, simulator execution, headset execution, player comfort, and performance measurements separate. Reading Meta documentation or passing a simulator check does not prove a real-device result. A plugin upgrade does not authorize changing project SDKs, installing apps on a device, publishing to a store, or modifying unrelated host configuration.

The plugin remains independently installed and licensed. AGDS does not bundle its contents or automatically install or upgrade it. Store game-specific evidence in the game repository, not shared AGDS source. If the host cannot expose the required plugin, report that limitation rather than claiming the same integration was validated on every host.
