"""Read-only bridge to an explicitly configured existing LabOS API.
No planning/design endpoints, writes, or automatic provider fallbacks are exposed.
"""
import hashlib
import json
from datetime import datetime, timezone
from urllib.parse import urlparse, urlencode
from urllib.request import Request, build_opener
from .databases import NoRedirect
from .validation import integer


class ReferenceAPI:
    def __init__(self, base_url, api_key=None, opener=None):
        parsed = urlparse(base_url)
        if (parsed.scheme not in ('https', 'http') or parsed.username or parsed.password or parsed.query or parsed.fragment
            or (parsed.scheme == 'http' and parsed.hostname not in ('localhost','127.0.0.1','::1'))):
            raise ValueError('Reference API requires HTTPS or explicit loopback HTTP, without URL credentials')
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.opener = opener or build_opener(NoRedirect())

    def get(self, path, params=None):
        url = self.base_url + path
        if params:
            url += '?' + urlencode(params)
        headers = {'Accept':'application/json'}
        if self.api_key:
            headers['Authorization'] = 'Bearer ' + self.api_key
        # No redirect following: a reference API credential must stay on its configured host.
        with self.opener.open(Request(url, headers=headers), timeout=20) as response:
            data = response.read(20_000_001)
        if len(data) > 20_000_000:
            raise ValueError('Reference response exceeds byte budget; response was not truncated')
        return {'result':json.loads(data), 'provenance': {'source_url':url,
            'response_sha256':hashlib.sha256(data).hexdigest(), 'retrieved_at':datetime.now(timezone.utc).isoformat()}}

    def inventory_search(self, query):
        if not isinstance(query,str) or not query.strip():
            raise ValueError('Supply a nonempty exact inventory query')
        return self.get('/inventory/search', {'q':query})

    def sequence_fetch(self, sequence_id):
        integer(sequence_id,'sequence_id',1)
        result = self.get(f'/sequences/{sequence_id}')
        if result['result'].get('id') != sequence_id:
            raise ValueError('Reference API returned a different sequence ID')
        return result
