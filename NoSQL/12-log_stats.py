#!/usr/bin/env python3
"""Summarize HTTP methods and status checks in Nginx logs."""

from pymongo import MongoClient


def log_stats(collection):
    """Print the total request count, method counts and status checks."""
    print("{} logs".format(collection.count_documents({})))
    print("Methods:")
    for method in ("GET", "POST", "PUT", "PATCH", "DELETE"):
        count = collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))
    checks = collection.count_documents({"method": "GET", "path": "/status"})
    print("{} status check".format(checks))


if __name__ == "__main__":
    with MongoClient("mongodb://127.0.0.1:27017") as client:
        log_stats(client.logs.nginx)
