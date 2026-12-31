pub fn validate_api_request(method: &str, request_path: &str) -> Result<(), String> {
    let (path, query) = request_path.split_once('?').unwrap_or((request_path, ""));
    let allowed_roots = [
        "/api/v1/health",
        "/api/v1/owner/",
        "/api/v1/system/",
        "/api/v1/patients",
        "/api/v1/coverages",
        "/api/v1/documents",
        "/api/v1/medication-statements",
        "/api/v1/import/",
        "/api/v1/export/",
        "/api/v1/consent/",
        "/api/v1/backup",
        "/api/v1/nostr/",
    ];
    let allowed_path = allowed_roots
        .iter()
        .any(|root| path == root.trim_end_matches('/') || path.starts_with(root));
    if !allowed_path
        || path.starts_with("//")
        || path.contains("..")
        || path.contains('\\')
        || path.bytes().any(|byte| byte.is_ascii_control())
        || (!query.is_empty()
            && (path != "/api/v1/coverages"
                || !query.strip_prefix("beneficiary_id=").is_some_and(|id| {
                    !id.is_empty()
                        && id
                            .bytes()
                            .all(|byte| byte.is_ascii_alphanumeric() || byte == b'-')
                })))
    {
        return Err("api_path_not_allowed".into());
    }
    if !["GET", "POST", "PUT", "DELETE"].contains(&method) {
        return Err("api_method_not_allowed".into());
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::validate_api_request;

    #[test]
    fn allows_sprint02_write_methods_and_coverage_query() {
        assert!(validate_api_request("PUT", "/api/v1/coverages/coverage-1").is_ok());
        assert!(validate_api_request("DELETE", "/api/v1/patients/patient-1").is_ok());
        assert!(validate_api_request("GET", "/api/v1/coverages?beneficiary_id=patient-1").is_ok());
        assert!(validate_api_request("POST", "/api/v1/import/fhir/preview").is_ok());
        assert!(validate_api_request("POST", "/api/v1/import/fhir/commit").is_ok());
        assert!(validate_api_request("POST", "/api/v1/owner/unlock").is_ok());
        assert!(validate_api_request("POST", "/api/v1/nostr/sync/run").is_ok());
    }

    #[test]
    fn rejects_unsupported_methods_and_arbitrary_query_strings() {
        assert_eq!(
            validate_api_request("PATCH", "/api/v1/patients/patient-1").unwrap_err(),
            "api_method_not_allowed"
        );
        assert_eq!(
            validate_api_request("GET", "/api/v1/coverages?owner=secret").unwrap_err(),
            "api_path_not_allowed"
        );
        assert_eq!(
            validate_api_request("GET", "/api/v1/coverages?beneficiary_id=a&x=b").unwrap_err(),
            "api_path_not_allowed"
        );
        assert_eq!(
            validate_api_request("GET", "/api/v1/debug/secrets").unwrap_err(),
            "api_path_not_allowed"
        );
    }
}
