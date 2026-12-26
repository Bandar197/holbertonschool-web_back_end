#!/usr/bin/env python3
"""Read documents from a MongoDB collection."""


def list_all(mongo_collection):
    """Return all documents as a list, empty if the collection is empty."""
    return list(mongo_collection.find())
