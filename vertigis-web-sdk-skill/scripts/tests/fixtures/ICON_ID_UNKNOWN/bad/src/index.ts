import type { LibraryRegistry } from "@vertigis/web/config";

export default function (registry: LibraryRegistry): void {
    registry.registerService({
        id: "acme-stations",
        iconId: "camera-360",
        getService: () => ({}),
    });
}
