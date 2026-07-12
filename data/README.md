# Data policy

Put received observations in `raw/`; files there are immutable and ignored by default. Record each source, license/access condition, timestamp, size, and SHA-256 checksum in a committed manifest under `manifests/`. Externally sourced data also requires a stable citation and must never be represented as original measurement.

Use `interim/` for reversible transformations, `processed/` for analysis-ready artifacts, and `external/` for locally staged third-party files. Derived manifests name source files/checksums, producing script, configuration, software version, seed, and timestamp. Never conceal exclusions or overwrite raw data.

Large-data storage has not been selected or configured. Git LFS, DVC, Zenodo, an institutional archive, or another system may be evaluated when a real dataset's size, licensing, permanence, and access requirements are known.
