# VertiGIS Studio Web SDK: Custom Services

## Overview
Services in VertiGIS Studio Web are application-level singletons that manage core business logic, background processing, shared state, and integrations. Unlike components, services do not render DOM elements.

---

## 1. Creating a Custom Service

Extend `ServiceBase` from `@vertigis/web/services`:

```typescript
// src/services/VehicleTrackingService.ts
import { ServiceBase } from "@vertigis/web/services";
import { inject } from "@vertigis/web/services";
import { MapModel } from "@vertigis/web/mapping";

export interface VehicleLocation {
    id: string;
    latitude: number;
    longitude: number;
    speed: number;
}

export default class VehicleTrackingService extends ServiceBase {
    private _pollingIntervalId: any;
    private _vehicles: Map<string, VehicleLocation> = new Map();

    // Lifecycle: initialize the service
    protected async _onInitialize(): Promise<void> {
        await super._onInitialize();
        console.log("VehicleTrackingService initialized.");
    }

    // Start background task
    public startTracking(intervalMs: number = 5000): void {
        if (this._pollingIntervalId) return;

        this._pollingIntervalId = setInterval(async () => {
            await this._fetchVehicleLocations();
        }, intervalMs);
    }

    // Stop background task
    public stopTracking(): void {
        if (this._pollingIntervalId) {
            clearInterval(this._pollingIntervalId);
            this._pollingIntervalId = null;
        }
    }

    private async _fetchVehicleLocations(): Promise<void> {
        try {
            const response = await fetch("https://api.example.com/vehicles");
            const data: VehicleLocation[] = await response.json();
            data.forEach((v) => this._vehicles.set(v.id, v));

            // Broadcast updates via command or event
            this.messages.commands.map.drawGraphic.execute({
                geometry: {
                    type: "point",
                    x: data[0]?.longitude,
                    y: data[0]?.latitude,
                    spatialReference: { wkid: 4326 }
                },
                symbol: {
                    type: "simple-marker",
                    color: "blue"
                }
            });
        } catch (error) {
            console.error("Failed to fetch vehicle locations", error);
        }
    }

    public getVehicle(id: string): VehicleLocation | undefined {
        return this._vehicles.get(id);
    }

    protected async _onDestroy(): Promise<void> {
        this.stopTracking();
        await super._onDestroy();
    }
}
```

---

## 2. Registering the Service

Register the service inside `src/index.ts`:

```typescript
// src/index.ts
import { LibraryRegistry } from "@vertigis/web/config";
import VehicleTrackingService from "./services/VehicleTrackingService";

export default function (registry: LibraryRegistry): void {
    registry.registerService({
        id: "vehicle-tracking-service",
        getService: (config) => new VehicleTrackingService(config),
    });

    // Expose service capabilities via commands
    registry.registerCommandHandler({
        name: "custom.start-vehicle-tracking",
        execute: async (args, context) => {
            const service = context.services.get("vehicle-tracking-service") as VehicleTrackingService;
            service?.startTracking(args?.interval);
        },
    });

    registry.registerCommandHandler({
        name: "custom.stop-vehicle-tracking",
        execute: async (args, context) => {
            const service = context.services.get("vehicle-tracking-service") as VehicleTrackingService;
            service?.stopTracking();
        },
    });
}
```

---

## 3. Injecting Services into Components & Other Services

```typescript
import { ComponentModelBase } from "@vertigis/web/models";
import { inject } from "@vertigis/web/services";
import VehicleTrackingService from "../../services/VehicleTrackingService";

export class DashboardWidgetModel extends ComponentModelBase {
    @inject("vehicle-tracking-service")
    vehicleService: VehicleTrackingService | undefined;

    public onStartClick(): void {
        this.vehicleService?.startTracking();
    }
}
```

---

## 4. Designer-Configurable Services

A service whose settings belong in `app.json` (and in Designer under **Services**) extends `ConfigurableServiceBase`, not `ServiceBase`. Register it with an `itemType`, `isDesignerConfigurable: true` and the three Designer callbacks. Add `loadOnStartup: true` when it must act before any panel opens (adding a map layer, handling map clicks): component models are created only when their panel or dialog first opens.

`src/services/StationService.ts`
```ts fragment
import type { Action } from "@vertigis/arcgis-extensions/support/Action";
import type { ServiceModelProperties } from "@vertigis/web/models";
import { ConfigurableServiceBase, serializable, type PropertyDefs } from "@vertigis/web/services";

interface StationServiceProperties extends ServiceModelProperties {
    itemId?: string;
    targets?: unknown[];
    fallback?: Action;
}

/** Copy to plain JSON, or undefined when the value refers back to itself. */
function plain<T>(value: T): T | undefined {
    try {
        return value === undefined ? undefined : (JSON.parse(JSON.stringify(value)) as T);
    } catch {
        return undefined;
    }
}

@serializable
export class StationService extends ConfigurableServiceBase<StationServiceProperties> {
    itemId = "";
    targets: unknown[] = [];
    fallback: Action | undefined;

    protected override _getSerializableProperties(): PropertyDefs<StationServiceProperties> {
        return {
            ...super._getSerializableProperties(),
            itemId: { serializeModes: ["initial"], default: "" },
            // Values that came from Designer pickers are saved as plain JSON copies.
            targets: { serializeModes: ["initial"], default: [], serialize: () => plain(this.targets) ?? [] },
            fallback: { serializeModes: ["initial"], serialize: () => plain(this.fallback) },
        };
    }
}
```

Settings types have value shapes of their own. Convert at the boundary in `getDesignerSettings` / `applyDesignerSettings`:

| Setting `type` | Designer edits | Convert |
| --- | --- | --- |
| `"command"` | `CommandSettings` (`{ action, arguments }`), not a runnable `Action` | `args.utils.commandUtilities.actionToCommandSettings(action)` when reading, `commandSettingsToAction(settings)` when applying. A command chain is saved as `{ action: "designer-command-chain", arguments: { action: [...] } }`; runtime code that may meet an unconverted value turns it into the `action` array before calling `messages.command()`. |
| `"integratedEditor"` with `editorLanguage: "json"` | A JSON value (array or object) | Return the value itself. `JSON.stringify` output is converted again and shows as one quoted string full of `\n` and `\"`. On apply, accept a value or text. |

**Save plain JSON.** Designer saves the app config as JSON after every settings change. A saved property that refers back to itself (a live object handed back by a picker) fails the save with `TypeError: cyclic object value` in `_serializeItem`. Give such properties a `serialize` hook that returns a plain JSON copy, as above, and log the property's name when a copy is impossible.

**Services read settings on the model.** `getDesignerSettings` reads `args.model.<property>`; `applyDesignerSettings` calls `applyServiceDesignerSettings(args)` first, then updates the model (for example through an `updateConfig()` method that also refreshes anything derived from the settings).

### Keeping a layer out of identify

When clicking a layer's features opens your own UI, take the layer out of identify so it does not also appear in identify results (map click identify and identify workflows). Identify skips a layer whose extension has `taskSettings.enableIdentify === false`:

```ts fragment
const extension = map.layerExtensions?.findByLayerId(layer.id);
if (extension) extension.taskSettings.enableIdentify = false;
```

The extension appears a moment after the layer joins the map, so retry briefly (or watch `map.map.allLayers`) when it is not there yet.
