import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://pegasus-api-qa.inseego.com"

COMMON_HEADERS = {
    "x-tenant-name": "VVDN DeviceSQA",
    "sec-ch-ua-platform": "\"Linux\"",
    "Cache-Control": "no-cache",
    "Referer": "https://pegasusqaapimanagement.developer.azure-api.net/",
    "x-application-name": "Inseego Connect",
    "x-ms-api-devportal": "templates",
    "sec-ch-ua": "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
    "sec-ch-ua-mobile": "?0",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
}

# ==================== TEST FUNCTIONS ====================
import requests

def test_tc_001_get_device_config_template_with_all_valid_headers():
    """
    Test ID: TC_001
    Name: Get device config template with all valid headers
    Expected: 200 OK
    """
    # The BASE_URL is expected to be a global variable
    # Example: BASE_URL = "https://pegasus-api-qa.inseego.com"
    path = "/inseego-connect-api/template/api/device-config-template/TemplateABC_1"
    url = f"{BASE_URL}{path}"

    headers = {
        "x-tenant-name": "VVDN DeviceSQA",
        "sec-ch-ua-platform": "\"Linux\"",
        "Cache-Control": "no-cache",
        "Referer": "https://pegasusqaapimanagement.developer.azure-api.net/",
        "x-application-name": "Inseego Connect",
        "x-ms-api-devportal": "templates",
        "sec-ch-ua": "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        "sec-ch-ua-mobile": "?0",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        "subscription-Key": "b3af1e95374e4093b28ed737b5c423f0"
    }

    response = requests.get(url, headers=headers)

    assert response.status_code == 200

    expected_response = {
        "status": True,
        "statusCode": "TEMPLATE_FETCH_SUCCESS",
        "data": {
            "templateName": "TemplateABC_1",
            "templateDescription": "",
            "deviceModel": "FX4100",
            "deviceFw": "1.071.1.6",
            "templateConfig": {
                "DataUsageSettings": {
                    "SIM": [
                        {
                            "WarningLevel": 80,
                            "CycleStartDay": 1,
                            "SlotNumber": 1,
                            "MeteredConnection": True,
                            "MaxUsageLevel": "0 GB"
                        }
                    ]
                },
                "SIMManagementSettings": {
                    "MTUSize": 1420
                },
                "IPSecVPNSettings": {
                    "VPNTunnels": [],
                    "EnableIPSecVPN": False
                },
                "LogsSettings": {
                    "LogsEnabled": False,
                    "DebugLogEnabledSystems": "",
                    "LogsDuration": 3,
                    "DebugLogDisabledSystems": ""
                }
            },
            "createdDate": "2025-11-06 07:11:33.323",
            "updatedDate": "2025-11-07 07:16:27.622",
            "dnsContentFilteringSettings": {},
            "configGroupTemplate": False
        }
    }
    # Note: A direct comparison might be brittle if date fields are dynamic.
    # Consider validating structure and types instead for more robust tests.
    assert response.json() == expected_response