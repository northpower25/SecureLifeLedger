type Props = {
  de: boolean;
};

const rows = [
  {
    de: "M2-A Identity und Anmeldung",
    en: "M2-A Identity and sign-in",
    implementation: "IMPLEMENTED",
    acceptance: "NOT_RUN",
    limitDe: "Windows Hello, TPM, zweites Windows-Konto und reale Passkey-Hardware benötigen manuelle Evidenz.",
    limitEn: "Windows Hello, TPM, a second Windows account and physical passkey evidence require manual verification.",
  },
  {
    de: "M2-B Nostr/Marmot und Geräte",
    en: "M2-B Nostr/Marmot and devices",
    implementation: "IMPLEMENTED",
    acceptance: "NOT_RUN",
    limitDe: "Die Zwei-Client-Synchronisation über ein reales Relay ist noch manuell zu bestätigen.",
    limitEn: "Two-client synchronization over a real relay still requires manual confirmation.",
  },
  {
    de: "M2-C Identity/Device-Autorisierung",
    en: "M2-C Identity/device authorization",
    implementation: "IMPLEMENTED",
    acceptance: "NOT_RUN",
    limitDe: "Eine Nostr-Signatur allein autorisiert nichts; Widerruf und unbekannte Events werden fail-closed behandelt.",
    limitEn: "A Nostr signature alone grants no access; revocation and unknown events are handled fail-closed.",
  },
  {
    de: "M2-D SQLCipher und Recovery",
    en: "M2-D SQLCipher and recovery",
    implementation: "IMPLEMENTED",
    acceptance: "NOT_RUN",
    limitDe: "Falschschlüssel, Manipulation, Neustart und Recovery sind im Diagnose-/Backup-Bereich ausführbar.",
    limitEn: "Wrong keys, tampering, restart and recovery can be exercised in the diagnostics and backup areas.",
  },
];

export function M2Status({ de }: Props) {
  return (
    <details className="m2-status">
      <summary>M2 {de ? "Funktionsgate" : "functional gate"}</summary>
      <div className="m2-status-table" role="table" aria-label="M2 functional status">
        <div className="m2-status-header" role="row">
          <span>{de ? "Bereich" : "Area"}</span>
          <span>{de ? "Implementierung" : "Implementation"}</span>
          <span>{de ? "Abnahme" : "Acceptance"}</span>
          <span>{de ? "Grenze" : "Limitation"}</span>
        </div>
        {rows.map((row) => (
          <div className="m2-status-row" role="row" key={row.en}>
            <strong>{de ? row.de : row.en}</strong>
            <span className="status implemented">{row.implementation}</span>
            <span className="status not-run">{row.acceptance}</span>
            <span>{de ? row.limitDe : row.limitEn}</span>
          </div>
        ))}
      </div>
      <p>
        {de
          ? "M2 gilt erst nach erfolgreicher Windows-/Hardware-/Relay-Abnahme und Daniel-Entscheidung als abgeschlossen."
          : "M2 is complete only after successful Windows, hardware and relay acceptance plus Daniel's decision."}
      </p>
    </details>
  );
}
