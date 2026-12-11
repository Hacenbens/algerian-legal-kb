# SC — Source collection rules

**What must be true before and while collecting from an institutional source.** Cite by id.

---

## SC-01 — Automated collection requires an established permission · REVIEW

**Rule.** A source is collected automatically only after its `collection_permission` in `registry/sources.csv` is set by a human (PR-01) from the site's terms of use or the institution's answer. A robots.txt file, or its absence, does not establish permission to reuse content.

**Why.** Public accessibility does not imply unrestricted bulk reuse. JORADP publishes no robots.txt at all (OBS-004), and the robots.txt of other sources say nothing about reuse (OBS-011).

## SC-02 — Transport security is never disabled · HALT

**Rule.** Connectors never disable TLS certificate verification. A source with an incomplete chain is handled by adding its issuer's intermediate CA to a pinned trust bundle kept in the repository.

**Why.** Two sources serve incomplete chains (OBS-005). Bypassing verification there would let a tampered document into the provenance chain that LD-01 guarantees.

## SC-03 — Original files are preserved byte-for-byte · HALT

**Rule.** Every collected file is stored unchanged, together with its source URL, retrieval timestamp, HTTP metadata and SHA-256 hash, before any processing.

**Why.** The original file is the evidence behind LD-01. A re-downloaded file may differ, because institutions replace files in place.
