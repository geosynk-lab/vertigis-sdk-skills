import type { LibraryRegistry } from "@vertigis/web/config";

import CameraIcon from "./CameraIcon";

export default function (registry: LibraryRegistry): void {
    registry.registerIcon({ id: "acme-camera-360", getComponentType: () => CameraIcon });
    registry.registerService({
        id: "acme-stations",
        iconId: "map-pin",
        getService: () => ({}),
    });
    registry.registerService({
        id: "acme-photos",
        iconId: "acme-camera-360",
        getService: () => ({}),
    });
}
