"""Injected into Python notebook kernels by run_notebooks.py only."""
import functools
import importlib
import json
import os

import convexpi.lab as _lab
import matplotlib
import websockets
from convexpi.arena.client import RemoteAgent as _RemoteAgent

matplotlib.use("Agg")
os.environ["CONVEXPI_API_KEY"] = "cpk_test_ci"
os.environ["CONVEXPI_API_URL"] = "https://example.invalid"
os.environ["CONVEXPI_COMPETITION"] = "ci-classroom"
_captured = []


def _capture_request(url, api_key, method="GET", payload=None):
    # Keep the published SDK's source conversion and request construction.
    assert method == "POST" and url == "https://example.invalid/api/submissions"
    assert payload["slug"] == "ci-classroom"
    _captured.append(payload)
    return {"submission": {"id": "ci-dry-run", "status": "pending"}}


importlib.import_module("convexpi.lab.submit")._request = _capture_request
_lab.submit = functools.partial(_lab.submit, wait=False)


class _Replay:
    """Exercise Mission 2's direct websocket loop without joining a live game."""
    async def __aenter__(self):
        self.tick = 0
        return self

    async def __aexit__(self, *args):
        pass

    async def send(self, message):
        assert json.loads(message)["type"] in ("join", "orders")

    async def recv(self):
        return json.dumps({"initial_cash_cents": 100_000})

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.tick == 200:
            raise StopAsyncIteration
        self.tick += 1
        mid = 10000 + self.tick % 5
        return json.dumps(dict(type="tick", tick=self.tick, best_bid=mid-5, best_ask=mid+5,
                               last_price=mid, depth={}, recent_trades=[], position=0,
                               cash=100_000, my_open_orders=[]))


async def _offline_run(self, *args, **kwargs):
    pass


_RemoteAgent.run = _offline_run
websockets.connect = lambda *args, **kwargs: _Replay()
