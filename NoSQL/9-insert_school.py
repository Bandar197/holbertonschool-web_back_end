#!/usr/bin/env python3
"""Create school documents from keyword arguments."""


def insert_school(mongo_collection, **kwargs):
    """Insert one school and return its MongoDB identifier."""
    return mongo_collection.insert_one(kwargs).inserted_id
