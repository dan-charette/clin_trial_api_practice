import pytest
from unittest.mock import patch, Mock

from search_by_compound import search_trials_by_compound


# Sample API response to reuse across tests
SAMPLE_API_RESPONSE = {
    "studies": [
        {
            "protocolSection": {
                "identificationModule": {
                    "nctId": "NCT12345678",
                    "briefTitle": "Study of Drug X for Multiple Sclerosis"
                }
            }
        },
        {
            "protocolSection": {
                "identificationModule": {
                    "nctId": "NCT87654321",
                    "briefTitle": "Drug X Phase 2 Trial"
                }
            }
        }
    ]
}


class TestSearchTrialsByCompound:
    """Tests for the search_trials_by_compound function."""

    @patch("search_by_compound.requests.get")
    def test_returns_studies_on_success(self, mock_get):
        """Test that the function returns studies when API call succeeds."""
        mock_get.return_value.json.return_value = SAMPLE_API_RESPONSE
        mock_get.return_value.raise_for_status = Mock()

        results = search_trials_by_compound("ocrelizumab")

        assert len(results) == 2
        assert results[0]["protocolSection"]["identificationModule"]["nctId"] == "NCT12345678"
        assert results[1]["protocolSection"]["identificationModule"]["nctId"] == "NCT87654321"

    @patch("search_by_compound.requests.get")
    def test_returns_empty_list_when_no_studies(self, mock_get):
        """Test that the function returns empty list when no studies found."""
        mock_get.return_value.json.return_value = {"studies": []}
        mock_get.return_value.raise_for_status = Mock()

        results = search_trials_by_compound("nonexistent_compound")

        assert results == []

    @patch("search_by_compound.requests.get")
    def test_returns_empty_list_when_studies_key_missing(self, mock_get):
        """Test that the function handles missing 'studies' key gracefully."""
        mock_get.return_value.json.return_value = {}
        mock_get.return_value.raise_for_status = Mock()

        results = search_trials_by_compound("some_compound")

        assert results == []

    @patch("search_by_compound.requests.get")
    def test_calls_api_with_correct_parameters(self, mock_get):
        """Test that the API is called with the correct parameters."""
        mock_get.return_value.json.return_value = {"studies": []}
        mock_get.return_value.raise_for_status = Mock()

        search_trials_by_compound("rituximab")

        mock_get.assert_called_once()
        call_args = mock_get.call_args

        assert call_args[0][0] == "https://clinicaltrials.gov/api/v2/studies"

        params = call_args[1]["params"]
        assert params["query.cond"] == "Multiple Sclerosis"
        assert params["query.intr"] == "rituximab"
        assert params["filter.overallStatus"] == "RECRUITING"

    @patch("search_by_compound.requests.get")
    def test_raises_exception_on_api_error(self, mock_get):
        """Test that HTTP errors are propagated."""
        mock_get.return_value.raise_for_status.side_effect = Exception("API Error")

        with pytest.raises(Exception, match="API Error"):
            search_trials_by_compound("some_compound")
