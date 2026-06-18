from typing import Any, Dict, List, Optional

class DataAuditor:
    """Audits scraped data for missing fields and type correctness."""

    def __init__(self) -> None:
        pass

    def check_missing_fields(
        self, data: Dict[str, Any], required_fields: List[str]
    ) -> List[str]:
        """Return a list of required fields that are missing or empty in data."""
        missing: List[str] = []
        for field in required_fields:
            value = data.get(field)
            if value is None or (isinstance(value, str) and value.strip() == ""):
                missing.append(field)
        return missing

    def check_types(
        self, data: Dict[str, Any], type_map: Dict[str, type]
    ) -> List[str]:
        """Return a list of fields whose values do not match the expected type."""
        mismatches: List[str] = []
        for field, expected_type in type_map.items():
            value = data.get(field)
            if value is None:
                # missing fields are handled separately
                continue
            if not isinstance(value, expected_type):
                mismatches.append(
                    f"{field}: expected {expected_type.__name__}, got {type(value).__name__}"
                )
        return mismatches

    def audit(
        self,
        data: Dict[str, Any],
        required_fields: List[str],
        type_map: Dict[str, type],
    ) -> Dict[str, Any]:
        """Perform a full audit and return a report dictionary."""
        missing = self.check_missing_fields(data, required_fields)
        type_errors = self.check_types(data, type_map)
        return {
            "missing_fields": missing,
            "type_errors": type_errors,
            "passed": len(missing) == 0 and len(type_errors) == 0,
        }
