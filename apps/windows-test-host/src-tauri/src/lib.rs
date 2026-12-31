use serde::Serialize;

const IMPLEMENTED: &str = "IMPLEMENTED";
const NOT_IMPLEMENTED: &str = "NOT_IMPLEMENTED";

#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct ComponentStatus {
    pub id: &'static str,
    pub name: &'static str,
    pub status: &'static str,
    pub detail: &'static str,
}

pub fn component_statuses() -> Vec<ComponentStatus> {
    vec![
        ComponentStatus {
            id: "host",
            name: "Windows Host",
            status: IMPLEMENTED,
            detail: "Lokaler Tauri-Testhost ist verfügbar.",
        },
        ComponentStatus {
            id: "identity",
            name: "Identity",
            status: NOT_IMPLEMENTED,
            detail: "Legacy-Integration ist nicht aktiv.",
        },
        ComponentStatus {
            id: "authentication",
            name: "Authentifizierung",
            status: NOT_IMPLEMENTED,
            detail: "Passkey, TOTP, Windows Hello und DPAPI sind nicht aktiv.",
        },
        ComponentStatus {
            id: "devices",
            name: "Geräte",
            status: NOT_IMPLEMENTED,
            detail: "Kopplung, Widerruf und Geräte-Lifecycle sind nicht aktiv.",
        },
        ComponentStatus {
            id: "sync",
            name: "Synchronisation",
            status: NOT_IMPLEMENTED,
            detail: "Nostr/Marmot, Outbox und Sync sind nicht aktiv.",
        },
        ComponentStatus {
            id: "storage",
            name: "Storage",
            status: NOT_IMPLEMENTED,
            detail: "SQLCipher, Recovery und persistente Testdaten sind nicht aktiv.",
        },
        ComponentStatus {
            id: "diagnostics",
            name: "Diagnostik",
            status: IMPLEMENTED,
            detail: "Komponentenstatus und offene Grenzen werden lokal angezeigt.",
        },
    ]
}

#[tauri::command]
fn get_host_status() -> Vec<ComponentStatus> {
    component_statuses()
}

pub fn run() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![get_host_status])
        .run(tauri::generate_context!())
        .expect("SecureLifeLedger-Testhost konnte nicht gestartet werden");
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reports_every_required_area_without_simulated_success() {
        let statuses = component_statuses();
        let ids: Vec<_> = statuses.iter().map(|component| component.id).collect();

        assert_eq!(
            ids,
            [
                "host",
                "identity",
                "authentication",
                "devices",
                "sync",
                "storage",
                "diagnostics"
            ]
        );
        assert_eq!(
            statuses
                .iter()
                .filter(|component| component.status == IMPLEMENTED)
                .count(),
            2
        );
        assert!(
            statuses
                .iter()
                .filter(|component| component.id != "host" && component.id != "diagnostics")
                .all(|component| component.status == NOT_IMPLEMENTED)
        );
    }
}
