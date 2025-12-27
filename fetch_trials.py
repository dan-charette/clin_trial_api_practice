import requests


def fetch_recruiting_ms_trials():
    """Fetch recruiting clinical trials for Multiple Sclerosis from ClinicalTrials.gov API v2."""
    base_url = "https://clinicaltrials.gov/api/v2/studies"

    params = {
        "query.cond": "Multiple Sclerosis",
        "filter.overallStatus": "RECRUITING",
        "pageSize": 5,
        "fields": "NCTId,BriefTitle"
    }

    response = requests.get(base_url, params=params)
    response.raise_for_status()

    data = response.json()
    studies = data.get("studies", [])

    print("Top 5 Recruiting Clinical Trials for Multiple Sclerosis:\n")
    print("-" * 80)

    for i, study in enumerate(studies, 1):
        protocol = study.get("protocolSection", {})
        id_module = protocol.get("identificationModule", {})
        nct_id = id_module.get("nctId", "N/A")
        title = id_module.get("briefTitle", "N/A")

        print(f"{i}. NCTId: {nct_id}")
        print(f"   Title: {title}")
        print("-" * 80)


if __name__ == "__main__":
    fetch_recruiting_ms_trials()
