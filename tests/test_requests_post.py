import pytest
from unittest.mock import patch
import requests
from collections.abc import Collection

def test_post_with_dict_str_collection_str():
    with patch('requests.Session') as mock_session:
        mock_response = requests.Response()
        mock_response.status_code = 200
        mock_session.return_value.request.return_value = mock_response
        
        d: dict[str, Collection[str]] = {'key': ['value1', 'value2']}
        response = requests.post('https://example.com', json=d)
        
        assert response.status_code == 200
        mock_session.return_value.request.assert_called_once_with('post', 'https://example.com', json=d)

def test_post_with_dict_str_object():
    with patch('requests.Session') as mock_session:
        mock_response = requests.Response()
        mock_response.status_code = 200
        mock_session.return_value.request.return_value = mock_response
        
        d: dict[str, object] = {'key': object()}
        response = requests.post('https://example.com', json=d)
        
        assert response.status_code == 200
        mock_session.return_value.request.assert_called_once_with('post', 'https://example.com', json=d)

def test_post_with_invalid_json_type():
    with pytest.raises(TypeError):
        requests.post('https://example.com', json=set([1, 2, 3]))  # set is not a valid JSON type
