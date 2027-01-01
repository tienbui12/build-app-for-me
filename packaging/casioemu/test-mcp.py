#!/usr/bin/env python3
"""Exercise the installed Linux MCP plugin using a synthetic, paused model."""

import argparse
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import time
import urllib.error
import urllib.request


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


class Client:
    def __init__(self):
        self.session = None
        self.protocol = None
        self.sequence = 0
        self.http = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def request(self, method, params=None, notification=False):
        self.sequence += 1
        payload = {"jsonrpc": "2.0", "method": method, "params": params or {}}
        if not notification:
            payload["id"] = self.sequence
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self.session:
            headers["MCP-Session-Id"] = self.session
            headers["MCP-Protocol-Version"] = self.protocol
        request = urllib.request.Request(
            "http://127.0.0.1:3001/mcp", data=json.dumps(payload).encode(), headers=headers
        )
        with self.http.open(request, timeout=5) as response:
            if notification:
                require(response.status == 202, "Notification was not accepted")
                return None
            result = json.load(response)
            require(result.get("id") == self.sequence, "JSON-RPC response ID mismatch")
            require("error" not in result, f"JSON-RPC error: {result}")
            if method == "initialize":
                self.session = response.headers.get("MCP-Session-Id")
                self.protocol = result["result"]["protocolVersion"]
                require(bool(self.session), "Initialize did not return an MCP session")
            return result["result"]

    def tool(self, tool_name, **arguments):
        result = self.request("tools/call", {"name": tool_name, "arguments": arguments})
        require(not result.get("isError"), f"{tool_name} failed: {result}")
        return result["structuredContent"]


def exercise(client):
    initialized = client.request("initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {},
        "clientInfo": {"name": "casioemu-linux-ci", "version": "1.0"},
    })
    require(initialized["serverInfo"]["name"] == "casioemu-mcp", "Unexpected MCP server")
    client.request("notifications/initialized", notification=True)
    client.request("ping")
    tools = client.request("tools/list")["tools"]
    names = {tool["name"] for tool in tools}
    expected = {"get_status", "pause", "resume", "step_into", "list_registers", "read_memory",
                "write_register", "disassemble", "save_snapshot", "load_snapshot", "keyboard_key"}
    require(expected <= names and len(names) >= 53, "Incomplete debugger tool catalogue")
    status = client.tool("get_status")
    require(status["model_name"] == "CI synthetic debugger fixture", "Unexpected model")
    require(status["paused"], "Fixture did not start paused")
    registers = client.tool("list_registers")["registers"]
    require(bool(registers), "No registers returned")
    previous = client.tool("read_register", name="r0")["value"]
    client.tool("write_register", name="r0", value=7)
    require(client.tool("read_register", name="r0")["value"] == 7, "Register write did not persist")
    client.tool("write_register", name="r0", value=previous)
    require(len(client.tool("read_memory", address=0, size=16)["bytes"]) == 16, "Memory read failed")
    # The debugger decodes the model ROM asynchronously after opening its window.
    deadline = time.monotonic() + 30
    while True:
        lines = client.tool("disassemble", address=0, count=8)["lines"]
        if lines or time.monotonic() >= deadline:
            break
        time.sleep(0.1)
    require(bool(lines), "Disassembly did not become ready within 30 seconds")
    invalid = client.request("tools/call", {
        "name": "read_memory", "arguments": {"address": -1, "size": 1}
    })
    require(invalid.get("isError"), "Negative memory address was accepted")
    client.tool("add_execution_breakpoint", address=8)
    require(8 in client.tool("list_execution_breakpoints")["breakpoints"], "Breakpoint missing")
    client.tool("remove_execution_breakpoint", address=8)
    client.tool("keyboard_key", ki=0, ko=0, pressed=True)
    client.tool("keyboard_key", ki=0, ko=0, pressed=False)
    client.tool("keyboard_release_all")
    snapshot = client.tool("save_snapshot", label="Linux MCP synthetic smoke test")["id"]
    client.tool("load_snapshot", id=snapshot)
    client.tool("delete_snapshot", id=snapshot)
    before = client.tool("get_status")["program_counter"]
    client.tool("step_into")
    deadline = time.monotonic() + 5
    after = before
    while time.monotonic() < deadline:
        status = client.tool("get_status")
        after = status["program_counter"]
        if status["paused"] and after != before:
            break
        time.sleep(0.05)
    require(status["paused"] and after != before, "Single step did not advance PC and pause")
    print(json.dumps({"result": "PASS", "transport": "Streamable HTTP", "tools": len(names),
                      "registers": len(registers), "pc_before": before, "pc_after": after}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, nargs="?")
    parser.add_argument("--executable", default="casioemu")
    parser.add_argument("--lifecycle-host", type=Path)
    parser.add_argument("--plugin-dir", type=Path)
    parser.add_argument("--log", type=Path, required=True)
    args = parser.parse_args()
    if args.lifecycle_host:
        require(args.plugin_dir is not None, "--plugin-dir is required with --lifecycle-host")
        command = [str(args.lifecycle_host.resolve()), str(args.plugin_dir.resolve())]
    else:
        require(args.model is not None, "A synthetic model directory is required")
        command = ["stdbuf", "-oL", "-eL", args.executable, f"model={args.model.resolve()}", "paused=1"]
    with socket.socket() as probe:
        require(probe.connect_ex(("127.0.0.1", 3001)) != 0, "Port 3001 is already in use")
    with args.log.open("w") as log:
        process = subprocess.Popen(
            command, stdin=subprocess.PIPE,
            stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
        )
        try:
            client = Client()
            deadline = time.monotonic() + 45
            while True:
                require(process.poll() is None, f"Emulator exited early: {process.returncode}")
                try:
                    with client.http.open("http://127.0.0.1:3001/health", timeout=1) as response:
                        require(json.load(response)["status"] == "ok", "MCP health check failed")
                    break
                except (urllib.error.URLError, TimeoutError):
                    if time.monotonic() >= deadline:
                        raise RuntimeError("MCP plugin did not become ready within 45 seconds")
                    time.sleep(0.2)
            if args.lifecycle_host:
                client.request("initialize", {"protocolVersion": "2025-11-25", "capabilities": {},
                                              "clientInfo": {"name": "linux-lifecycle-ci", "version": "1.0"}})
                require(len(client.request("tools/list")["tools"]) >= 53, "Tool catalogue missing")
                unavailable = client.request("tools/call", {"name": "get_status", "arguments": {}})
                require(unavailable.get("isError"), "Host without debugger should return an error")
                # Keep an SSE client connected while stopping, to catch hanging server workers.
                request = urllib.request.Request("http://127.0.0.1:3001/sse", headers={"Connection": "close"})
                with client.http.open(request, timeout=5) as stream:
                    require(stream.readline().startswith(b"event: endpoint"), "Legacy SSE endpoint missing")
                    process.stdin.write(b"\n")
                    process.stdin.flush()
                    require(process.wait(timeout=8) == 0, "Native plugin host failed to shut down")
                    stream.read()
                print("PASS: Linux plugin discovery, HTTP, tool catalogue, SSE and graceful teardown", flush=True)
            else:
                exercise(client)
                require(process.poll() is None, "Emulator exited during MCP calls")
        finally:
            # Kill the isolated process group, including the optional crash handler.
            # Graceful plugin teardown is tested separately with the native loader host.
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait(timeout=10)
            process.stdin.close()


if __name__ == "__main__":
    main()
