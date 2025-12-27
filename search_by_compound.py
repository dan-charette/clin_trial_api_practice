import requests


def search_trials_by_compound(compound_name):
    """Search for recruiting MS trials by compound/active ingredient name."""
    base_url = "https://clinicaltrials.gov/api/v2/studies"

    params = {
        "query.cond": "Multiple Sclerosis",
        "query.intr": compound_name,
        "filter.overallStatus": "RECRUITING",
        "pageSize": 100,
        "fields": "NCTId,BriefTitle"
    }

    response = requests.get(base_url, params=params)
    response.raise_for_status()

    data = response.json()
    studies = data.get("studies", [])

    return studies


def main():
    compound = input("Enter compound/active ingredient name to search: ").strip()

    if not compound:
        print("No compound name entered. Exiting.")
        return

    print(f"\nSearching for recruiting MS trials with '{compound}'...\n")

    studies = search_trials_by_compound(compound)

    if not studies:
        print(f"No recruiting trials found for '{compound}' in Multiple Sclerosis.")
        return

    print(f"Found {len(studies)} recruiting trial(s):\n")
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
    main()
