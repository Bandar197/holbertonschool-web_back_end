#!/usr/bin/env python3
"""Find schools by a topic they teach."""


def schools_by_topic(mongo_collection, topic):
    """Return all schools whose topics array contains the given topic."""
    return list(mongo_collection.find({"topics": topic}))
