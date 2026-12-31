"""
Typed records of `tracking`, built from files that their schemas have validated.

Each module holds one family of records. A record holds the fields that its file states and no
computed value; its group `planning` is carried as a read-only mapping that `tracking` never reads.
"""
